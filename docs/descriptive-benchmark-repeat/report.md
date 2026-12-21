# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v1**. Completed **27 of 27** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 27
- **scored** — 27
- **inferred** — 25
- **empty skipped** — 2
- **exact pct** — 74.07
- **within half pct** — 81.48
- **mae** — 0.25925925925925924
- **mean difference** — 0.18518518518518517
- **false full credit** — 1
- **zero mark accuracy pct** — 100.0
- **invalid responses** — 0
- **provider failures** — 0
- **latency median s** — 55.301
- **latency p95 s** — 69.977

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| APIs and technical fundamentals | 3 | 3 | 100.0 | 100.0 | 0.0 |
| AS2 connectivity | 3 | 3 | 100.0 | 100.0 | 0.0 |
| DSV architecture | 3 | 3 | 66.67 | 100.0 | 0.16666666666666666 |
| EDI acknowledgments | 3 | 3 | 33.33 | 66.67 | 0.5 |
| ESB and standard maps | 3 | 3 | 100.0 | 100.0 | 0.0 |
| IBM ACE and integration concepts | 3 | 3 | 66.67 | 66.67 | 0.3333333333333333 |
| Lightwell rules and identities | 3 | 3 | 66.67 | 66.67 | 0.3333333333333333 |
| SFTP connectivity | 3 | 3 | 100.0 | 100.0 | 0.0 |
| X12 and EDIFACT | 3 | 3 | 33.33 | 33.33 | 1.0 |

## By category

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| Contradictory answer | 2 | 2 | 0.0 | 0.0 | 1.5 |
| Correct but incomplete | 2 | 2 | 50.0 | 50.0 | 0.5 |
| Detailed but partially incorrect answer | 2 | 2 | 0.0 | 0.0 | 1.0 |
| Empty answer | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Fully correct | 8 | 8 | 100.0 | 100.0 | 0.0 |
| Irrelevant answer | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Missing important technical details | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Partially correct | 3 | 3 | 66.67 | 100.0 | 0.16666666666666666 |
| Technically incorrect | 2 | 2 | 100.0 | 100.0 | 0.0 |
| Very short answer | 2 | 2 | 50.0 | 100.0 | 0.25 |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | 4.00 | 0.0 | 38.754 | scored |
| 1-2 | Correct but incomplete | 2.00 | 3.00 | 1.0 | 41.109 | scored |
| 1-3 | Contradictory answer | 1.00 | 3.00 | 2.0 | 55.867 | scored |
| 2-1 | Very short answer | 1.00 | 1.50 | 0.5 | 43.395 | scored |
| 2-2 | Technically incorrect | 0.00 | 0.00 | 0.0 | 68.364 | scored |
| 2-3 | Detailed but partially incorrect answer | 3.00 | 4.00 | 1.0 | 45.538 | scored |
| 3-1 | Fully correct | 4.00 | 4.00 | 0.0 | 38.013 | scored |
| 3-2 | Missing important technical details | 2.00 | 2.00 | 0.0 | 41.036 | scored |
| 3-3 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 40.433 | scored |
| 4-1 | Fully correct | 4.00 | 4.00 | 0.0 | 51.719 | scored |
| 4-2 | Partially correct | 2.00 | 2.00 | 0.0 | 55.301 | scored |
| 4-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 5-1 | Fully correct | 4.00 | 4.00 | 0.0 | 53.969 | scored |
| 5-2 | Partially correct | 1.50 | 2.00 | 0.5 | 55.981 | scored |
| 5-3 | Technically incorrect | 0.00 | 0.00 | 0.0 | 69.977 | scored |
| 6-1 | Fully correct | 4.00 | 4.00 | 0.0 | 54.824 | scored |
| 6-2 | Correct but incomplete | 2.00 | 2.00 | 0.0 | 67.049 | scored |
| 6-3 | Very short answer | 1.00 | 1.00 | 0.0 | 66.672 | scored |
| 7-1 | Fully correct | 4.00 | 4.00 | 0.0 | 66.067 | scored |
| 7-2 | Contradictory answer | 1.00 | 2.00 | 1.0 | 116.542 | scored |
| 7-3 | Missing important technical details | 2.00 | 2.00 | 0.0 | 65.938 | scored |
| 8-1 | Fully correct | 4.00 | 4.00 | 0.0 | 46.462 | scored |
| 8-2 | Detailed but partially incorrect answer | 3.00 | 2.00 | 1.0 | 53.44 | scored |
| 8-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 9-1 | Fully correct | 4.00 | 4.00 | 0.0 | 67.756 | scored |
| 9-2 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 63.476 | scored |
| 9-3 | Partially correct | 2.00 | 2.00 | 0.0 | 64.902 | scored |

## Slowest requests

- 7-2 (Lightwell rules and identities) took 116.542 seconds (scored).
- 5-3 (DSV architecture) took 69.977 seconds (scored).
- 2-2 (EDI acknowledgments) took 68.364 seconds (scored).
- 9-1 (APIs and technical fundamentals) took 67.756 seconds (scored).
- 6-2 (ESB and standard maps) took 67.049 seconds (scored).

## Largest mark differences

- 1-3 (Contradictory answer) received 3.00 against a reference of 1.00.
- 1-2 (Correct but incomplete) received 3.00 against a reference of 2.00.
- 2-3 (Detailed but partially incorrect answer) received 4.00 against a reference of 3.00.
- 7-2 (Contradictory answer) received 2.00 against a reference of 1.00.
- 8-2 (Detailed but partially incorrect answer) received 2.00 against a reference of 3.00.
