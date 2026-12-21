# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v2**. Completed **1 of 1** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 1
- **scored** — 0
- **inferred** — 1
- **empty skipped** — 0
- **exact pct** — —
- **within half pct** — —
- **all case exact pct** — 0.0
- **all case within half pct** — 0.0
- **mae** — —
- **mean difference** — —
- **false full credit** — 0
- **zero mark accuracy pct** — —
- **invalid responses** — 1
- **provider failures** — 0
- **latency median s** — 111.975
- **latency p95 s** — 111.975
- **telemetry cases** — 1
- **median generated tokens** — 441
- **median generation s** — 109.011289

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| X12 and EDIFACT | 1 | 0 | — | — | — |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Contradictory answer | 1 | 0 | — | — | — |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-3 | Contradictory answer | 1.00 | — | — | 111.975 | invalid_provider_response |

## Slowest requests

- 1-3 (X12 and EDIFACT) took 111.975 seconds (invalid_provider_response).
