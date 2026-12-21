import hashlib
import json
import math
from decimal import Decimal, InvalidOperation
from pathlib import Path
from statistics import mean, median
from time import perf_counter

from django.core.management.base import BaseCommand, CommandError

from assessments.descriptive_grading import ProviderFailure, configured_provider


DATASET = Path(__file__).resolve().parents[2] / "benchmark" / "descriptive_cases.json"
TEXT_FIELDS = ("id", "domain", "category", "question", "expected_answer", "evaluation_guidelines")


def load_cases(raw):
    cases = json.loads(raw, parse_float=Decimal)
    if not isinstance(cases, list) or not cases:
        raise ValueError("Expected a nonempty list of cases.")
    seen = set()
    for case in cases:
        if not isinstance(case, dict) or any(
            not isinstance(case.get(key), str) or not case[key].strip() for key in TEXT_FIELDS
        ) or not isinstance(case.get("candidate_answer"), str):
            raise ValueError("Each case requires an ID, domain, category, rubric and answer.")
        case_id = case["id"]
        try:
            maximum = Decimal(str(case["maximum_marks"]))
            reference = Decimal(str(case["reference_marks"]))
            if not 0 < maximum <= Decimal("99999.5") or not 0 <= reference <= maximum:
                raise ValueError
            if maximum % Decimal("0.5") or reference % Decimal("0.5"):
                raise ValueError
            if not case["candidate_answer"].strip() and reference:
                raise ValueError
        except (InvalidOperation, KeyError, ValueError):
            raise ValueError(f"Invalid maximum or reference mark for {case_id}.") from None
        if case_id in seen:
            raise ValueError(f"Duplicate case ID {case_id}.")
        seen.add(case_id)
        case["maximum_marks"], case["reference_marks"] = str(maximum), str(reference)
    return cases


def metrics(rows):
    scored = [row for row in rows if row["marks"] is not None]
    differences = [Decimal(row["marks"]) - Decimal(row["reference_marks"]) for row in scored]
    zero_cases = [row for row in rows if Decimal(row["reference_marks"]) == 0]
    latencies = sorted(row["seconds"] for row in rows if row["seconds"] is not None)
    tokens = [row["ollama"]["eval_count"] for row in rows if "eval_count" in row.get("ollama", {})]
    generation = [row["ollama"]["eval_duration"] / 1e9 for row in rows if "eval_duration" in row.get("ollama", {})]
    return {
        "cases": len(rows), "scored": len(scored),
        "inferred": sum(row["seconds"] is not None for row in rows),
        "empty_skipped": sum(row["status"] == "empty_skipped" for row in rows),
        "exact_pct": round(100 * sum(diff == 0 for diff in differences) / len(scored), 2) if scored else None,
        "within_half_pct": round(100 * sum(abs(diff) <= Decimal("0.5") for diff in differences) / len(scored), 2) if scored else None,
        "all_case_exact_pct": round(100 * sum(diff == 0 for diff in differences) / len(rows), 2) if rows else None,
        "all_case_within_half_pct": round(100 * sum(abs(diff) <= Decimal("0.5") for diff in differences) / len(rows), 2) if rows else None,
        "mae": float(mean(map(abs, differences))) if scored else None,
        "mean_difference": float(mean(differences)) if scored else None,
        "false_full_credit": sum(
            Decimal(row["marks"]) == Decimal(row["maximum_marks"]) > Decimal(row["reference_marks"]) for row in scored
        ),
        "zero_mark_accuracy_pct": round(100 * sum(
            row["marks"] is not None and Decimal(row["marks"]) == 0 for row in zero_cases
        ) / len(zero_cases), 2) if zero_cases else None,
        "invalid_responses": sum(row["status"] == "invalid_provider_response" for row in rows),
        "provider_failures": sum(row["status"] not in ("scored", "empty_skipped", "invalid_provider_response") for row in rows),
        "latency_median_s": median(latencies) if latencies else None,
        "latency_p95_s": latencies[math.ceil(len(latencies) * .95) - 1] if latencies else None,
        "telemetry_cases": len(tokens),
        "median_generated_tokens": median(tokens) if tokens else None,
        "median_generation_s": median(generation) if generation else None,
    }


def write_reports(output, run):
    rows = run["results"]
    run["metrics"] = metrics(rows)
    for field in ("domain", "category"):
        run[f"by_{field}"] = {
            value: metrics([row for row in rows if row[field] == value])
            for value in sorted({row[field] for row in rows})
        }
    lines = [
        "# Descriptive grading benchmark", "",
        f"Model **{run['model']}**, prompt **{run['prompt_version']}**. "
        f"Completed **{len(rows)} of {run['target_cases']}** cases.", "",
        "Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, "
        "including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.", "",
    ]
    lines += [f"- **{key.replace('_', ' ')}** — {value if value is not None else '—'}"
              for key, value in run["metrics"].items()]
    for field in ("domain", "category"):
        lines += ["", f"## By {field}", "", "| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |", "|---|---:|---:|---:|---:|---:|"]
        for value, group in run[f"by_{field}"].items():
            results = [group[key] for key in ("cases", "scored", "exact_pct", "within_half_pct", "mae")]
            lines.append(f"| {value} | " + " | ".join("—" if item is None else str(item) for item in results) + " |")
    lines += ["", "## Cases", "", "| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |",
              "|---|---|---:|---:|---:|---:|---|"]
    for row in rows:
        values = [row[key] for key in ("id", "category", "reference_marks", "marks", "absolute_error", "seconds", "status")]
        if row["status"] == "empty_skipped":
            values[3] = "—"
        lines.append("| " + " | ".join("—" if item is None else str(item).replace("|", "\\|") for item in values) + " |")
    slowest = sorted((row for row in rows if row["seconds"] is not None), key=lambda row: row["seconds"], reverse=True)
    if slowest:
        lines += ["", "## Slowest requests", ""]
        lines += [f"- {row['id']} ({row['domain']}) took {row['seconds']} seconds ({row['status']})."
                  for row in slowest[:5]]
    errors = sorted((row for row in rows if row["absolute_error"]), key=lambda row: row["absolute_error"], reverse=True)
    if errors:
        lines += ["", "## Largest mark differences", ""]
        lines += [f"- {row['id']} ({row['category']}) received {row['marks']} against a reference of "
                  f"{row['reference_marks']}." for row in errors[:5]]
    for name, content in (("results.json", json.dumps(run, indent=2)), ("report.md", "\n".join(lines) + "\n")):
        temp = output / f"{name}.tmp"
        temp.write_text(content, encoding="utf-8")
        temp.replace(output / name)


class Command(BaseCommand):
    help = "Run a sequential descriptive grading benchmark using synthetic data and the configured local provider."

    def add_arguments(self, parser):
        parser.add_argument("--dataset", type=Path, default=DATASET)
        parser.add_argument("--output", type=Path, default=Path("benchmark-results"))
        parser.add_argument("--limit", type=int)
        parser.add_argument("--dry-run", action="store_true")
        parser.add_argument("--resume", action="store_true")

    def handle(self, *args, **options):
        try:
            raw = options["dataset"].read_bytes()
            cases = load_cases(raw)
        except (OSError, ValueError) as error:
            raise CommandError(f"Invalid benchmark dataset ({error}).") from error
        limit = options["limit"]
        if limit is not None and limit < 1:
            raise CommandError("--limit must be positive.")
        cases = cases[:limit]
        if options["dry_run"]:
            self.stdout.write(f"Validated dataset. {len(cases)} cases selected.")
            return
        provider = configured_provider()
        if provider is None:
            raise CommandError("Set a valid local descriptive grading provider.")
        output = options["output"]
        path = output / "results.json"
        signature = {"dataset_sha256": hashlib.sha256(raw).hexdigest(), "model": provider.model,
                     "prompt_version": provider.prompt_version, "timeout_seconds": provider.timeout}
        run = signature | {"results": []}
        if options["resume"]:
            try:
                run = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as error:
                raise CommandError(f"Cannot resume benchmark ({error}).") from error
            if any(run.get(key) != value for key, value in signature.items()):
                raise CommandError("Resume requires the same dataset, model, prompt version and timeout.")
            if [row["id"] for row in run["results"]] != [case["id"] for case in cases[:len(run["results"])]]:
                raise CommandError("Existing results must be a prefix of the selected cases.")
        elif path.exists():
            raise CommandError("Results already exist. Use --resume or choose a different output directory.")
        run["target_cases"] = len(cases)
        output.mkdir(parents=True, exist_ok=True)
        if len(run["results"]) < len(cases) and any(
            case["candidate_answer"].strip() for case in cases[len(run["results"]):]
        ):
            try:
                provider.readiness()
            except ProviderFailure as error:
                raise CommandError(f"Local benchmark provider is unavailable ({error}).") from error
        for case in cases[len(run["results"]):]:
            row = self.evaluate(provider, case)
            run["results"].append(row)
            write_reports(output, run)
            self.stdout.write(f"{row['id']} {row['status']} ({row['seconds']} s)")
        write_reports(output, run)

    @staticmethod
    def evaluate(provider, case):
        row = {key: case[key] for key in ("id", "domain", "category", "reference_marks", "maximum_marks")}
        row.update(marks="0.00", absolute_error=0, seconds=None, status="empty_skipped")
        if not case["candidate_answer"].strip():
            return row
        started = perf_counter()
        try:
            rubric = {"text": case["question"], "expected_answer": case["expected_answer"],
                      "evaluation_guidelines": case["evaluation_guidelines"], "language": ""}
            proposal = provider.propose(rubric, case["candidate_answer"], Decimal(case["maximum_marks"]),
                                        report_metrics=lambda values: row.update(ollama=values))
        except ProviderFailure as error:
            row.update(marks=None, absolute_error=None, status=str(error), diagnostic=error.reason)
        else:
            marks = proposal["awarded_marks"]
            row.update(marks=marks, absolute_error=float(abs(Decimal(marks) - Decimal(case["reference_marks"]))),
                       status="scored", proposal=proposal)
        row["seconds"] = round(perf_counter() - started, 3)
        return row
