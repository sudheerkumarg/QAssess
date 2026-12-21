# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v3**. Completed **27 of 27** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 27
- **scored** — 20
- **inferred** — 25
- **empty skipped** — 2
- **exact pct** — 80.0
- **within half pct** — 85.0
- **all case exact pct** — 59.26
- **all case within half pct** — 62.96
- **mae** — 0.225
- **mean difference** — 0.125
- **false full credit** — 0
- **zero mark accuracy pct** — 33.33
- **invalid responses** — 7
- **provider failures** — 0
- **latency median s** — 37.303
- **latency p95 s** — 69.839
- **telemetry cases** — 25
- **median generated tokens** — 138
- **median generation s** — 30.788796

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| APIs and technical fundamentals | 3 | 2 | 50.0 | 50.0 | 0.5 |
| AS2 connectivity | 3 | 2 | 100.0 | 100.0 | 0.0 |
| DSV architecture | 3 | 2 | 50.0 | 100.0 | 0.25 |
| EDI acknowledgments | 3 | 1 | 100.0 | 100.0 | 0.0 |
| ESB and standard maps | 3 | 3 | 100.0 | 100.0 | 0.0 |
| IBM ACE and integration concepts | 3 | 3 | 100.0 | 100.0 | 0.0 |
| Lightwell rules and identities | 3 | 1 | 100.0 | 100.0 | 0.0 |
| SFTP connectivity | 3 | 3 | 100.0 | 100.0 | 0.0 |
| X12 and EDIFACT | 3 | 3 | 33.33 | 33.33 | 1.0 |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Contradictory answer | 2 | 1 | 0.0 | 0.0 | 2.0 |
| Correct but incomplete | 2 | 2 | 50.0 | 50.0 | 0.5 |
| Detailed but partially incorrect answer | 2 | 1 | 100.0 | 100.0 | 0.0 |
| Empty answer | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Fully correct | 8 | 7 | 100.0 | 100.0 | 0.0 |
| Irrelevant answer | 2 | 0 | — | — | — |
| Missing important technical details | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Partially correct | 3 | 3 | 33.33 | 66.67 | 0.5 |
| Technically incorrect | 2 | 0 | — | — | — |
| Very short answer | 2 | 2 | 100.0 | 100.0 | 0.0 |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | 4.00 | 0.0 | 70.493 | scored |
| 1-2 | Correct but incomplete | 2.00 | 3.00 | 1.0 | 49.623 | scored |
| 1-3 | Contradictory answer | 1.00 | 3.00 | 2.0 | 51.533 | scored |
| 2-1 | Very short answer | 1.00 | 1.00 | 0.0 | 36.278 | scored |
| 2-2 | Technically incorrect | 0.00 | — | — | 33.167 | invalid_provider_response |
| 2-3 | Detailed but partially incorrect answer | 3.00 | — | — | 69.839 | invalid_provider_response |
| 3-1 | Fully correct | 4.00 | 4.00 | 0.0 | 47.092 | scored |
| 3-2 | Missing important technical details | 2.00 | 2.00 | 0.0 | 41.035 | scored |
| 3-3 | Irrelevant answer | 0.00 | — | — | 18.269 | invalid_provider_response |
| 4-1 | Fully correct | 4.00 | 4.00 | 0.0 | 41.98 | scored |
| 4-2 | Partially correct | 2.00 | 2.00 | 0.0 | 29.023 | scored |
| 4-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 5-1 | Fully correct | 4.00 | 4.00 | 0.0 | 37.303 | scored |
| 5-2 | Partially correct | 1.50 | 2.00 | 0.5 | 27.748 | scored |
| 5-3 | Technically incorrect | 0.00 | — | — | 32.611 | invalid_provider_response |
| 6-1 | Fully correct | 4.00 | 4.00 | 0.0 | 54.093 | scored |
| 6-2 | Correct but incomplete | 2.00 | 2.00 | 0.0 | 30.773 | scored |
| 6-3 | Very short answer | 1.00 | 1.00 | 0.0 | 27.127 | scored |
| 7-1 | Fully correct | 4.00 | — | — | 57.156 | invalid_provider_response |
| 7-2 | Contradictory answer | 1.00 | — | — | 43.497 | invalid_provider_response |
| 7-3 | Missing important technical details | 2.00 | 2.00 | 0.0 | 28.726 | scored |
| 8-1 | Fully correct | 4.00 | 4.00 | 0.0 | 40.141 | scored |
| 8-2 | Detailed but partially incorrect answer | 3.00 | 3.00 | 0.0 | 31.725 | scored |
| 8-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 9-1 | Fully correct | 4.00 | 4.00 | 0.0 | 59.724 | scored |
| 9-2 | Irrelevant answer | 0.00 | — | — | 19.124 | invalid_provider_response |
| 9-3 | Partially correct | 2.00 | 1.00 | 1.0 | 25.839 | scored |

## Slowest requests

- 1-1 (X12 and EDIFACT) took 70.493 seconds (scored).
- 2-3 (EDI acknowledgments) took 69.839 seconds (invalid_provider_response).
- 9-1 (APIs and technical fundamentals) took 59.724 seconds (scored).
- 7-1 (Lightwell rules and identities) took 57.156 seconds (invalid_provider_response).
- 6-1 (ESB and standard maps) took 54.093 seconds (scored).

## Largest mark differences

- 1-3 (Contradictory answer) received 3.00 against a reference of 1.00.
- 1-2 (Correct but incomplete) received 3.00 against a reference of 2.00.
- 9-3 (Partially correct) received 1.00 against a reference of 2.00.
- 5-2 (Partially correct) received 2.00 against a reference of 1.50.
