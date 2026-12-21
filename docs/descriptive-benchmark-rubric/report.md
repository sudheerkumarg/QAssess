# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v2**. Completed **2 of 27** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 2
- **scored** — 0
- **inferred** — 2
- **empty skipped** — 0
- **exact pct** — —
- **within half pct** — —
- **mae** — —
- **mean difference** — —
- **false full credit** — 0
- **zero mark accuracy pct** — —
- **invalid responses** — 0
- **provider failures** — 2
- **latency median s** — 90.30199999999999
- **latency p95 s** — 90.412

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| X12 and EDIFACT | 2 | 0 | — | — | — |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Correct but incomplete | 1 | 0 | — | — | — |
| Fully correct | 1 | 0 | — | — | — |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | — | — | 90.192 | provider_unreachable |
| 1-2 | Correct but incomplete | 2.00 | — | — | 90.412 | provider_unreachable |

## Slowest requests

- 1-2 (X12 and EDIFACT) took 90.412 seconds (provider_unreachable).
- 1-1 (X12 and EDIFACT) took 90.192 seconds (provider_unreachable).
