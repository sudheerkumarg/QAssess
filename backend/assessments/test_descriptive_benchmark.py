import json
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import SimpleTestCase

from .descriptive_grading import ProviderFailure
from .management.commands.benchmark_descriptive_grading import DATASET, load_cases, metrics


class DescriptiveBenchmarkTests(SimpleTestCase):
    def setUp(self):
        self.cases = json.loads(DATASET.read_text(encoding="utf-8"))

    def test_dataset_requires_unique_ids_valid_marks_and_empty_reference(self):
        self.assertEqual(len(load_cases(DATASET.read_bytes())), 27)
        expected = self.cases[0]
        for cases in ([expected, expected], [expected | {"reference_marks": "1.25"}],
                      [expected | {"reference_marks": "4.50"}], [expected | {"candidate_answer": " "}]):
            with self.subTest(cases=cases), self.assertRaises(ValueError):
                load_cases(json.dumps(cases))

    @patch("assessments.management.commands.benchmark_descriptive_grading.configured_provider")
    def test_dry_run_never_initializes_the_provider(self, provider):
        call_command("benchmark_descriptive_grading", "--dry-run", stdout=StringIO())
        provider.assert_not_called()

    @patch("assessments.management.commands.benchmark_descriptive_grading.configured_provider")
    def test_resume_keeps_completed_results_and_continues_after_provider_errors(self, configured):
        provider = configured.return_value
        provider.model = "test-model"
        provider.prompt_version = "descriptive-local-v3"
        provider.timeout = 120
        provider.propose.side_effect = [
            {"awarded_marks": "3.50"}, ProviderFailure("provider_unreachable", transient=True),
            ProviderFailure("invalid_provider_response"),
        ]
        with TemporaryDirectory() as temp:
            output = Path(temp)
            args = {"output": output, "stdout": StringIO()}
            call_command("benchmark_descriptive_grading", limit=1, **args)
            call_command("benchmark_descriptive_grading", "--resume", limit=3, **args)
            results = json.loads((output / "results.json").read_text())
            self.assertTrue((output / "report.md").is_file())
            self.assertEqual([row["status"] for row in results["results"]], [
                "scored", "provider_unreachable", "invalid_provider_response",
            ])
            self.assertEqual(results["metrics"]["provider_failures"], 1)
            self.assertEqual(results["metrics"]["invalid_responses"], 1)
            self.assertEqual(provider.propose.call_count, 3)
            self.assertNotIn("reference_marks", provider.propose.call_args.args[0])
            provider.model = "different-model"
            with self.assertRaisesMessage(CommandError, "Resume requires the same"):
                call_command("benchmark_descriptive_grading", "--resume", **args)

    @patch("assessments.management.commands.benchmark_descriptive_grading.configured_provider")
    def test_empty_answers_skip_inference_and_score_zero_without_database_access(self, configured):
        # SimpleTestCase blocks DB queries, so this also verifies the command cannot finalize an evaluation.
        with TemporaryDirectory() as temp:
            output = Path(temp)
            dataset = output / "empty.json"
            empty = next(case for case in self.cases if not case["candidate_answer"])
            dataset.write_text(json.dumps([empty]))
            provider = Mock(model="fake", prompt_version="descriptive-local-v3", timeout=120)
            configured.return_value = provider
            call_command("benchmark_descriptive_grading", dataset=dataset, output=output, stdout=StringIO())
            row = json.loads((output / "results.json").read_text())["results"][0]
            self.assertEqual((row["status"], row["marks"]), ("empty_skipped", "0.00"))
            provider.readiness.assert_not_called()
            provider.propose.assert_not_called()

    def test_metrics_include_bias_agreement_and_false_full_credit(self):
        rows = [
            {"marks": "4", "maximum_marks": "4", "reference_marks": "3.5", "status": "scored", "seconds": 1},
            {"marks": "0", "maximum_marks": "4", "reference_marks": "0", "status": "scored", "seconds": 3},
        ]
        summary = metrics(rows)
        for field, expected in {
            "exact_pct": 50, "within_half_pct": 100, "mae": .25, "mean_difference": .25,
            "false_full_credit": 1, "zero_mark_accuracy_pct": 100, "latency_median_s": 2, "latency_p95_s": 3,
        }.items():
            self.assertEqual(summary[field], expected)
