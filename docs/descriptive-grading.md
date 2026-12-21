# Descriptive grading in isolated staging

QAssess can request a local Ollama grading proposal for a submitted, nonblank descriptive answer when its published question has automatic mode. The worker receives question content and answers from the frozen attempt. Candidate identity fields stay out of the request. Use synthetic answers for evaluation and benchmarking.

## Windows setup

1. Install [Ollama for Windows](https://ollama.com/download/windows). If it is running, right-click Ollama in the notification area and choose **Quit Ollama**.
2. Open **Edit environment variables for your account** from Start. Add the user variable `OLLAMA_NO_CLOUD` with value `1`, then confirm the dialog.
3. Launch Ollama again from Start. Open a new PowerShell window and run the commands below. Verify the latest server startup reports `Ollama cloud disabled: true` before enabling the QAssess worker.

```powershell
Get-Content "$env:LOCALAPPDATA\Ollama\server.log" -Tail 100 | Select-String 'Ollama cloud disabled'
Invoke-RestMethod http://127.0.0.1:11434/api/version
ollama pull qwen3:4b-instruct-2507-q4_K_M
```

Set these values in the QAssess Compose environment. The application uses the configured local endpoint and rejects cloud tags and remote model metadata. Ollama's cloud setting controls the runtime itself. [Ollama local configuration](https://docs.ollama.com/faq)

| Variable | Value |
| --- | --- |
| `DESCRIPTIVE_GRADING_PROVIDER` | `ollama` |
| `DESCRIPTIVE_GRADING_VERSION` | Defaults to `v1`. Use `v2` or `v3` only for an explicit experiment. |
| `DESCRIPTIVE_GRADING_MODEL` | Installed model tag. First benchmark candidate is `qwen3:4b-instruct-2507-q4_K_M`. |
| `DESCRIPTIVE_GRADING_ENDPOINT` | Defaults to `http://host.docker.internal:11434` for development Compose and `http://127.0.0.1:11434` for a host-side worker. |
| `DESCRIPTIVE_GRADING_TIMEOUT` | Socket timeout from 1 to 120 seconds. Default 90. Use 120 for the initial CPU-only smoke test. |
| `DESCRIPTIVE_GRADING_KEEP_ALIVE` | Defaults to `10m`. Use a duration such as `30m` or `1h30m`, integer seconds, `0` to unload after a request, or `-1` to keep the model loaded. |

```powershell
cd C:\QAssess
docker compose build backend
docker compose --profile descriptive-grading run --rm --no-deps descriptive-grading python manage.py grade_descriptive_answers --check
```

The command checks the configured model endpoint from the worker container. It uses model metadata, so it can run without PostgreSQL and sends only the model name. If host access fails, check the Ollama listener and Windows firewall for Docker Desktop access. Keep port 11434 unexposed to other machines.

```powershell
docker compose --profile descriptive-grading up -d
docker compose logs --tail 100 descriptive-grading
```

The worker checks model readiness at startup, every 60 seconds, and on the next polling cycle after inference fails. An unavailable runtime pauses new claims and retries readiness after 15 seconds. Readiness reads model metadata and does not load or unload model weights.

Worker logs show readiness, idle polls, claims, inference outcomes, and scheduled retries. One worker processes one eligible answer at a time, oldest first. An attempt can show zero tries while older jobs are running. `grade_descriptive_answers --once` processes up to one eligible answer using the normal queue order.

Nonblank descriptive answers queue when the **published question snapshot** says Automatic. The submission service queues them even if the Ollama worker is offline. Staff can still mark a pending answer manually. The worker polls PostgreSQL every five seconds and retries transient failures up to three total attempts with backoff. Expired leases allow another worker to reclaim interrupted work. A duplicate provider request is possible after a crash, but a late result cannot replace a newer claim or a staff mark. Provider failures leave the awarded mark empty.

## Verify a complete local grading run

Run these from `C:\QAssess` after configuring Ollama and the Compose environment. The probe sends a synthetic EDI answer through the real QAssess provider and validates the returned proposal. The fixture command creates and submits a synthetic exam through the delivery services. It leaves the exam unpublished so candidates cannot see it in the catalogue.

```powershell
docker compose --profile descriptive-grading up -d --build
docker compose exec descriptive-grading python manage.py descriptive_grading_demo --probe
docker compose exec backend python manage.py descriptive_grading_demo --create
```

Copy the printed attempt ID. Check the row after the worker has had time to infer, then open **Evaluations** and search for **LOCAL AI DEMO**. Open the attempt to see the proposed marks and feedback. Proposals must be in half-mark increments and staff finalize the marks.

```powershell
docker compose exec backend python manage.py descriptive_grading_demo --attempt <attempt-id>
```

For a previously skipped job, the same command shows the frozen mode and fallback reason. If the frozen mode is `auto` and the row has `automatic_grading_unavailable`, run the command again with `--requeue`. It queues only a nonblank, untouched answer skipped by the old configuration gate. If the mode is `manual` or `legacy`, set the Question Bank mode to Automatic and publish a new version for future attempts. Existing attempts retain their published policy.

Open the attempt in **Evaluations** to read the proposal. **Use proposed marks** fills the mark field so an evaluator can accept or edit it, add comments, and finalize using the existing workflow. Proposed marks and provider metadata are audited independently from the final staff mark. Provider output does not contain calibrated confidence, so every proposal requires staff review.

The current production Compose topology needs an isolated worker-to-runtime connection before enabling this integration. Validate the configured model with representative synthetic answers before operational use.

## Repeat the descriptive grading benchmark

The checked-in dataset has 27 synthetic answers across nine domains. The reference marks were assigned before inference using each case's point-by-point rubric. Missing elements earn no credit, a contradiction cancels credit for the element it contradicts, and unrelated or empty answers receive zero. DSV and Lightwell examples use hypothetical configurations. Their rubrics avoid assumptions about internal deployment details.

From PowerShell in `C:\QAssess`, with the local Ollama model installed and the Compose grading configuration set:

```powershell
docker compose build backend
docker compose --profile descriptive-grading run --rm --no-deps descriptive-grading python manage.py benchmark_descriptive_grading --dry-run
docker compose --profile descriptive-grading run --rm --no-deps -v "${PWD}/docs:/benchmark-output" descriptive-grading python manage.py benchmark_descriptive_grading --output /benchmark-output/descriptive-benchmark
```

The last command saves `docs/descriptive-benchmark/results.json` and `docs/descriptive-benchmark/report.md` after each case. Add `--limit 3` for a short run. Add `--resume` to the same output command to continue with the same dataset, model, and prompt. A resume keeps all recorded outcomes, including failures. To rerun failed cases, start a fresh output directory. Use `--dataset` with a path visible inside the container to load a custom JSON dataset. The benchmark bypasses exam setup and sends only synthetic answers and rubrics through the existing proposal provider. It does not use the grading queue or any database tables.

Exact and within-half-mark agreement and mean error use recorded marks, including the two empty answers skipped as zero by policy, and exclude failed requests. Read those figures with the scored count, failure count, and per-domain results. This dataset provides an engineering baseline. Subject-matter reviewers should validate the references before using the measurements to make grading decisions.

## Scoring versions

V1 is the default and keeps the original grading prompt, schema, and total-mark validation. V2 and V3 are experimental. Select a version on the one-off benchmark container to keep the regular worker on V1.

V3 asks for a score, a short explanation, flat lists of supported and missing concepts and incorrect claims, and brief answer evidence. The backend validates the private reply and converts it to the existing staff proposal format. It reduces a full-credit proposal by half a mark when the reply itself identifies a missing concept or material error. Staff still assess whether the model found the right evidence and apply or override the proposal.

V3 rejection diagnostics are fixed codes such as `schema_fields`, `marks_out_of_bounds`, `marks_not_half_increment`, and `timeout`. Worker logs and benchmark artifacts can record the code without including the raw rejected response or the candidate answer. New benchmark runs also record Ollama's token counts and generation timings when the server returns them. The original V1 and V2 benchmark reports captured wall-clock latency and did not capture token counts or detailed rejection codes.

```powershell
docker compose --profile descriptive-grading run --rm --no-deps -e DESCRIPTIVE_GRADING_VERSION=v3 -e DESCRIPTIVE_GRADING_TIMEOUT=120 -v "${PWD}/docs:/benchmark-output" descriptive-grading python manage.py benchmark_descriptive_grading --output /benchmark-output/descriptive-benchmark-v3-repeat
```

### V2 rubric-element experiment

The `descriptive-local-v2` prompt asks Ollama to extract the independently scored concepts from the expected answer and marking guidelines. Each element carries an allocation, earned marks, an evidence-based explanation, and a status of supported, partial, missing, or contradicted. Explicit weights and rules in the marking guidelines guide this step.

The backend validates the private model response, verifies that element allocations sum to the question's maximum rounded down to the nearest half mark, and caps missing and contradicted elements at zero. It sums earned marks in Decimal arithmetic and rejects scores outside their element bounds or off the half-mark grid. It then converts the element details to the existing staff proposal format. The model still identifies the concepts and interprets the evidence, so staff must check its judgments.

Use a fresh output directory for the v2 benchmark. The resume command rejects checkpoints saved with a different prompt version. The original and repeat benchmarks remain the v1 references.

## Compare models on the same laptop

The [model comparison report](descriptive-model-comparison/report.md) records the verified tags and why the larger models were blocked on this laptop. Run one candidate at a time when Windows has room for its weights and runtime overhead. In the local development project, stop the idle grading worker for the run so it cannot process live queue jobs on the same Ollama server. Start it again after the experiment.

```powershell
cd C:\QAssess
docker compose build backend
docker compose --profile descriptive-grading stop descriptive-grading
ollama ps
```

Use `ollama stop <loaded-tag>` for any idle resident model before loading the next one. In the following block, run only one model and output-directory pair at a time.

```powershell
$model = 'qwen3:4b-instruct-2507-q4_K_M'
$run = 'qwen3-4b'
# For the next run use these two assignments after stopping the prior model.
# $model = 'qwen3:8b-q4_K_M'
# $run = 'qwen3-8b'
# $model = 'qwen2.5:7b-instruct-q4_K_M'
# $run = 'qwen25-7b'
ollama pull $model
$out = "$PWD\docs\descriptive-model-comparison\$run-live"
New-Item -ItemType Directory -Force -Path $out | Out-Null

$loadBody = @{
    model = $model
    stream = $false
    keep_alive = '10m'
    options = @{ num_gpu = 0; num_ctx = 4096 }
} | ConvertTo-Json -Depth 4
$load = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:11434/api/generate -ContentType 'application/json' -Body $loadBody -TimeoutSec 120
$load | Select-Object model,load_duration,done_reason | ConvertTo-Json | Set-Content "$out\cold-load.json"
ollama ps

docker compose --profile descriptive-grading run --rm --no-deps -e "DESCRIPTIVE_GRADING_MODEL=$model" -e DESCRIPTIVE_GRADING_VERSION=v1 -e DESCRIPTIVE_GRADING_TIMEOUT=120 -v "${PWD}/docs:/benchmark-output" descriptive-grading python manage.py benchmark_descriptive_grading --output "/benchmark-output/descriptive-model-comparison/$run-live"
ollama stop $model
```

Record host memory from a second PowerShell window during both loading and inference. The following example writes samples every five seconds. Replace `qwen3-4b` with the current run name and stop the sampler with Ctrl+C after the benchmark.

```powershell
$ramLog = 'C:\QAssess\docs\descriptive-model-comparison\qwen3-4b-live\memory.csv'
$physicalBytes = (Get-CimInstance Win32_OperatingSystem).TotalVisibleMemorySize * 1KB
while ($true) {
    $m = Get-CimInstance Win32_PerfFormattedData_PerfOS_Memory
    $page = (Get-CimInstance Win32_PageFileUsage | Measure-Object CurrentUsage -Sum).Sum
    [pscustomobject]@{
        AtUtc = [DateTime]::UtcNow.ToString('o')
        AvailableMiB = $m.AvailableMBytes
        UsedPhysicalMiB = [math]::Round($physicalBytes / 1MB - $m.AvailableMBytes)
        CommitHeadroomMiB = [math]::Round(($m.CommitLimit - $m.CommittedBytes) / 1MB)
        PagesInputPerSec = $m.PagesInputPersec
        PagesOutputPerSec = $m.PagesOutputPersec
        PageFileUsedMiB = $page
    } | Export-Csv -Path $ramLog -Append -NoTypeInformation
    Start-Sleep -Seconds 5
}
```

Use the maximum observed `UsedPhysicalMiB` and minimum `AvailableMiB` from these samples. Sustained paging or a sluggish desktop is a reason to stop the candidate and unload it. Cold-load duration is reported in nanoseconds when provided by Ollama. Compare the warm-run timings, valid proposal counts, token telemetry and all-case accuracy from the new result files. Each run uses the same V1 prompt, schema, dataset order and 120-second timeout. When finished, restore the worker with `docker compose --profile descriptive-grading start descriptive-grading`.
