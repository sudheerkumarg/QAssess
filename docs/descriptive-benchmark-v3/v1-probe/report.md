# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v1**. Completed **1 of 1** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 1
- **scored** — 1
- **inferred** — 1
- **empty skipped** — 0
- **exact pct** — 0.0
- **within half pct** — 0.0
- **all case exact pct** — 0.0
- **all case within half pct** — 0.0
- **mae** — 1.0
- **mean difference** — 1.0
- **false full credit** — 0
- **zero mark accuracy pct** — —
- **invalid responses** — 0
- **provider failures** — 0
- **latency median s** — 71.716
- **latency p95 s** — 71.716
- **telemetry cases** — 1
- **median generated tokens** — 264
- **median generation s** — 69.887802

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| X12 and EDIFACT | 1 | 1 | 0.0 | 0.0 | 1.0 |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Contradictory answer | 1 | 1 | 0.0 | 0.0 | 1.0 |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-3 | Contradictory answer | 1.00 | 2.00 | 1.0 | 71.716 | scored |

## Slowest requests

- 1-3 (X12 and EDIFACT) took 71.716 seconds (scored).

## Largest mark differences

- 1-3 (Contradictory answer) received 2.00 against a reference of 1.00.
