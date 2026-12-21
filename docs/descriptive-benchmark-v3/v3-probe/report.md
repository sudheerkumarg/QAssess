# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v3**. Completed **1 of 1** cases.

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
- **zero mark accuracy pct** — 0.0
- **invalid responses** — 1
- **provider failures** — 0
- **latency median s** — 36.338
- **latency p95 s** — 36.338
- **telemetry cases** — 1
- **median generated tokens** — 119
- **median generation s** — 33.16404

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| EDI acknowledgments | 1 | 0 | — | — | — |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Technically incorrect | 1 | 0 | — | — | — |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 2-2 | Technically incorrect | 0.00 | — | — | 36.338 | invalid_provider_response |

## Slowest requests

- 2-2 (EDI acknowledgments) took 36.338 seconds (invalid_provider_response).
