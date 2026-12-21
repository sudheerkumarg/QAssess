# Descriptive grading benchmark

Model **qwen3:4b-instruct-2507-q4_K_M**, prompt **descriptive-local-v1**. Completed **27 of 27** cases.

Agreement and error use cases with numeric marks. Zero-mark accuracy uses all zero-reference cases, including empty submissions skipped by policy. Latency includes failed requests and excludes skipped cases.

- **cases** — 27
- **scored** — 27
- **inferred** — 25
- **empty skipped** — 2
- **exact pct** — 77.78
- **within half pct** — 81.48
- **mae** — 0.24074074074074073
- **mean difference** — 0.16666666666666666
- **false full credit** — 1
- **zero mark accuracy pct** — 100.0
- **invalid responses** — 0
- **provider failures** — 0
- **latency median s** — 54.2
- **latency p95 s** — 79.844

## By domain

| Group | Cases | Scored | Exact % | Within 0.5 % | MAE |
|---|---:|---:|---:|---:|---:|
| APIs and technical fundamentals | 3 | 3 | 100.0 | 100.0 | 0.0 |
| AS2 connectivity | 3 | 3 | 100.0 | 100.0 | 0.0 |
| DSV architecture | 3 | 3 | 66.67 | 100.0 | 0.16666666666666666 |
| EDI acknowledgments | 3 | 3 | 66.67 | 66.67 | 0.3333333333333333 |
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
| Very short answer | 2 | 2 | 100.0 | 100.0 | 0.0 |

## Cases

| ID | Category | Reference | AI marks | Absolute error | Seconds | Status |
|---|---|---:|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | 4.00 | 0.0 | 59.838 | scored |
| 1-2 | Correct but incomplete | 2.00 | 3.00 | 1.0 | 55.374 | scored |
| 1-3 | Contradictory answer | 1.00 | 3.00 | 2.0 | 70.254 | scored |
| 2-1 | Very short answer | 1.00 | 1.00 | 0.0 | 74.752 | scored |
| 2-2 | Technically incorrect | 0.00 | 0.00 | 0.0 | 79.898 | scored |
| 2-3 | Detailed but partially incorrect answer | 3.00 | 4.00 | 1.0 | 54.326 | scored |
| 3-1 | Fully correct | 4.00 | 4.00 | 0.0 | 42.571 | scored |
| 3-2 | Missing important technical details | 2.00 | 2.00 | 0.0 | 44.752 | scored |
| 3-3 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 48.144 | scored |
| 4-1 | Fully correct | 4.00 | 4.00 | 0.0 | 54.63 | scored |
| 4-2 | Partially correct | 2.00 | 2.00 | 0.0 | 56.75 | scored |
| 4-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 5-1 | Fully correct | 4.00 | 4.00 | 0.0 | 51.562 | scored |
| 5-2 | Partially correct | 1.50 | 2.00 | 0.5 | 48.072 | scored |
| 5-3 | Technically incorrect | 0.00 | 0.00 | 0.0 | 72.37 | scored |
| 6-1 | Fully correct | 4.00 | 4.00 | 0.0 | 44.563 | scored |
| 6-2 | Correct but incomplete | 2.00 | 2.00 | 0.0 | 44.937 | scored |
| 6-3 | Very short answer | 1.00 | 1.00 | 0.0 | 52.068 | scored |
| 7-1 | Fully correct | 4.00 | 4.00 | 0.0 | 55.112 | scored |
| 7-2 | Contradictory answer | 1.00 | 2.00 | 1.0 | 79.844 | scored |
| 7-3 | Missing important technical details | 2.00 | 2.00 | 0.0 | 49.9 | scored |
| 8-1 | Fully correct | 4.00 | 4.00 | 0.0 | 49.628 | scored |
| 8-2 | Detailed but partially incorrect answer | 3.00 | 2.00 | 1.0 | 49.74 | scored |
| 8-3 | Empty answer | 0.00 | — | 0 | — | empty_skipped |
| 9-1 | Fully correct | 4.00 | 4.00 | 0.0 | 57.208 | scored |
| 9-2 | Irrelevant answer | 0.00 | 0.00 | 0.0 | 44.667 | scored |
| 9-3 | Partially correct | 2.00 | 2.00 | 0.0 | 54.2 | scored |

## Slowest requests

- 2-2 (EDI acknowledgments) took 79.898 seconds (scored).
- 7-2 (Lightwell rules and identities) took 79.844 seconds (scored).
- 2-1 (EDI acknowledgments) took 74.752 seconds (scored).
- 5-3 (DSV architecture) took 72.37 seconds (scored).
- 1-3 (X12 and EDIFACT) took 70.254 seconds (scored).

## Largest mark differences

- 1-3 (Contradictory answer) received 3.00 against a reference of 1.00.
- 1-2 (Correct but incomplete) received 3.00 against a reference of 2.00.
- 2-3 (Detailed but partially incorrect answer) received 4.00 against a reference of 3.00.
- 7-2 (Contradictory answer) received 2.00 against a reference of 1.00.
- 8-2 (Detailed but partially incorrect answer) received 2.00 against a reference of 3.00.
