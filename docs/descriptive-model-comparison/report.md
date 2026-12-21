# Local model comparison

**Decision: keep Qwen3 4B with V1.** Its completed 27-case benchmark is the only measured grading run among the three candidates. The larger models were blocked at the laptop's memory preflight, before download or inference.

## Availability and hardware

| Model | Verified tag | Published artifact | Run |
|---|---|---:|---|
| Qwen3 4B Instruct | `qwen3:4b-instruct-2507-q4_K_M` | 2.5 GB | Installed. Historical V1 benchmark reused. |
| Qwen3 8B | `qwen3:8b-q4_K_M` | 5.2 GB | Registry manifest verified. Blocked by available RAM. |
| Qwen2.5 7B Instruct | `qwen2.5:7b-instruct-q4_K_M` | 4.7 GB | Registry manifest verified. Blocked by available RAM. |

Ollama lists Qwen3 8B as a hybrid thinking model. The official tag list does not show an 8B counterpart to the separate 4B Instruct 2507 release. The 8B tag in the table is the official instruction-tuned hybrid candidate. A future run should keep the existing V1 request parameters for every model and record this model-family difference. [Qwen3 tags](https://ollama.com/library/qwen3/tags) · [Qwen3 8B artifact](https://ollama.com/library/qwen3:8b-q4_K_M) · [Qwen2.5 7B artifact](https://ollama.com/library/qwen2.5:7b-instruct-q4_K_M)

After unloading the idle 4B model, Ollama reported zero loaded models. Three Windows samples showed **2,498–2,533 MiB physical memory available**, with **4,725–4,794 MiB of page-file space already in use**. Page-output rates were zero during those three samples. The measurements establish limited headroom and existing page-file use. They do not establish sustained swapping during inference. The artifact sizes are disk sizes and serve here as a preflight comparison, not measurements of working-set requirements. [Raw Windows samples](windows-memory-preflight.json)

The larger artifacts alone exceed the measured free physical RAM before allowing for runtime and context memory. A fresh cold 4B run also lacked headroom: the prior resident 4B session reported 3,186,108,660 bytes allocated by Ollama. No inference RAM peaks or model load durations were measured in this experiment.

## Benchmark results

| Metric | 4B historical V1 | 8B | 7B |
|---|---:|---:|---:|
| Valid proposals | 25/25 | Unmeasured | Unmeasured |
| Exact agreement, numeric / all cases | 77.78% / 77.78% | Unmeasured | Unmeasured |
| Within 0.5 marks, numeric / all cases | 81.48% / 81.48% | Unmeasured | Unmeasured |
| MAE / signed mean difference | 0.241 / +0.167 | Unmeasured | Unmeasured |
| Incorrect full-credit proposals | 1 | Unmeasured | Unmeasured |
| Zero-mark accuracy | 100% | Unmeasured | Unmeasured |
| Invalid responses / provider failures | 0 / 0 | Unmeasured | Unmeasured |
| Median / p95 wall latency | 54.20 / 79.84 s | Unmeasured | Unmeasured |

The baseline agreement denominators coincide because all 27 cases have numeric marks, including two blanks scored zero by policy. All-case agreement counts missing proposals as failures for a completed run. A hardware-blocked run has no grading denominator. The full historical baseline did not collect token counts, cold-load duration or host RAM telemetry. One previous 4B V1 replay of case 1-3 measured 264 generated tokens, a single-case observation outside the full baseline. [Historical cases](../descriptive-benchmark/results.json) · [Single-case replay](../descriptive-benchmark-v3/v1-probe/results.json)

| Case | Reference | 4B | 8B | 7B |
|---|---:|---:|---|---|
| 1-3, X12/EDIFACT contradiction | 1.00 | 3.00 | Unmeasured | Unmeasured |
| 2-3, incorrect 997 business-acceptance claim | 3.00 | 4.00 | Unmeasured | Unmeasured |
| 8-2, mixed IBM ACE answer | 3.00 | 2.00 | Unmeasured | Unmeasured |
| 3-3 and 9-2, irrelevant answers | 0 each | 0 each | Unmeasured | Unmeasured |
| 2-2, 4-3, 5-3 and 8-3, other zero-reference answers | 0 each | 0 each | Unmeasured | Unmeasured |

The baseline supports keeping the existing model under current hardware constraints. It does not rank the larger models or establish production grading accuracy. Staff approval remains required.
