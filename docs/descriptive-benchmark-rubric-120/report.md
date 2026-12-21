# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v2**. Completed **27 of 27** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 27
- **scored** — 20
- **inferred** — 25
- **empty skipped** — 2
- **exact pct** — 65.0
- **within half pct** — 90.0
- **mae** — 0.25
- **mean difference** — -0.25
- **false full credit** — 0
- **zero mark accuracy pct** — 83.33
- **invalid responses** — 6
- **provider failures** — 1
- **latency median s** — 88.978
- **latency p95 s** — 114.544

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| APIs and technical fundamentals | 3 | 2 | 100.0 | 100.0 | 0.0 |
| AS2 connectivity | 3 | 3 | 66.67 | 100.0 | 0.16666666666666666 |
| DSV architecture | 3 | 2 | 50.0 | 100.0 | 0.25 |
| EDI acknowledgments | 3 | 2 | 50.0 | 100.0 | 0.25 |
| ESB and standard maps | 3 | 2 | 50.0 | 100.0 | 0.25 |
| IBM ACE and integration concepts | 3 | 3 | 100.0 | 100.0 | 0.0 |
| Lightwell rules and identities | 3 | 2 | 50.0 | 100.0 | 0.25 |
| SFTP connectivity | 3 | 2 | 50.0 | 50.0 | 0.75 |
| X12 and EDIFACT | 3 | 2 | 50.0 | 50.0 | 0.5 |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Contradictory answer | 2 | 1 | 0.0 | 100.0 | 0.5 |
| Correct but incomplete | 2 | 1 | 100.0 | 100.0 | 0.0 |
| Detailed but partially incorrect answer | 2 | 1 | 100.0 | 100.0 | 0.0 |
| Empty answer | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Fully correct | 8 | 6 | 83.33 | 83.33 | 0.16666666666666666 |
| Irrelevant answer | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Missing important technical details | 2 | 2 | 50.0 | 100.0 | 0.25 |
| Partially correct | 3 | 2 | 0.0 | 50.0 | 1.0 |
| Technically incorrect | 2 | 1 | 100.0 | 100.0 | 0.0 |
| Very short answer | 2 | 2 | 0.0 | 100.0 | 0.5 |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | 3.00 | 1.0 | 114.544 | scored |
| 1-2 | Correct but incomplete | 2.00 | 2.00 | 0.0 | 76.864 | scored |
| 1-3 | Contradictory answer | 1.00 | — | — | 107.259 | invalid_provider_response |
| 2-1 | Very short answer | 1.00 | 0.50 | 0.5 | 74.307 | scored |
| 2-2 | Technically incorrect | 0.00 | 0.00 | 0.0 | 89.596 | scored |
| 2-3 | Detailed but partially incorrect answer | 3.00 | — | — | 120.505 | provider_unreachable |
| 3-1 | Fully correct | 4.00 | 4.00 | 0.0 | 98.924 | scored |
| 3-2 | Missing important technical details | 2.00 | 1.50 | 0.5 | 77.506 | scored |
| 3-3 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 76.281 | scored |
| 4-1 | Fully correct | 4.00 | — | — | 111.102 | invalid_provider_response |
| 4-2 | Partially correct | 2.00 | 0.50 | 1.5 | 88.978 | scored |
| 4-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 5-1 | Fully correct | 4.00 | 4.00 | 0.0 | 109.576 | scored |
| 5-2 | Partially correct | 1.50 | 1.00 | 0.5 | 85.586 | scored |
| 5-3 | Technically incorrect | 0.00 | — | — | 85.627 | invalid_provider_response |
| 6-1 | Fully correct | 4.00 | 4.00 | 0.0 | 74.73 | scored |
| 6-2 | Correct but incomplete | 2.00 | — | — | 74.036 | invalid_provider_response |
| 6-3 | Very short answer | 1.00 | 0.50 | 0.5 | 72.744 | scored |
| 7-1 | Fully correct | 4.00 | — | — | 98.333 | invalid_provider_response |
| 7-2 | Contradictory answer | 1.00 | 0.50 | 0.5 | 107.209 | scored |
| 7-3 | Missing important technical details | 2.00 | 2.00 | 0.0 | 93.507 | scored |
| 8-1 | Fully correct | 4.00 | 4.00 | 0.0 | 74.732 | scored |
| 8-2 | Detailed but partially incorrect answer | 3.00 | 3.00 | 0.0 | 95.628 | scored |
| 8-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 9-1 | Fully correct | 4.00 | 4.00 | 0.0 | 91.511 | scored |
| 9-2 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 74.35 | scored |
| 9-3 | Partially correct | 2.00 | — | — | 85.945 | invalid_provider_response |

## Slowest requests

- 2-3 (EDI acknowledgments) took 120.505 seconds (provider_unreachable).
- 1-1 (X12 and EDIFACT) took 114.544 seconds (scored).
- 4-1 (SFTP connectivity) took 111.102 seconds (invalid_provider_response).
- 5-1 (DSV architecture) took 109.576 seconds (scored).
- 1-3 (X12 and EDIFACT) took 107.259 seconds (invalid_provider_response).

## Largest mark differences

- 4-2 (Partially correct) received 0.50 against a reference of 2.00.
- 1-1 (Fully correct) received 3.00 against a reference of 4.00.
- 2-1 (Very short answer) received 0.50 against a reference of 1.00.
- 3-2 (Missing important technical details) received 1.50 against a reference of 2.00.
- 5-2 (Partially correct) received 1.00 against a reference of 1.50.
