# Descriptive grading v1 versus v2

Model `qwen3:4b-instruct-2507-q4_K_M`. Dataset SHA-256 `f97310acde1926da9838928972d64b9cc39f0161ded2c961aac769ee253bfd8c`. The v2 run uses a 120-second socket timeout. Original and repeat v1 results were preserved.

| Metric | Original baseline | V1 repeat | Rubric v2 | V2 minus original |
|---|---:|---:|---:|---:|
| Cases | 27.00 | 27.00 | 27.00 | 0.00 |
| Cases with numeric marks | 27.00 | 27.00 | 20.00 | -7.00 |
| Exact agreement (%) | 77.78 | 74.07 | 65.00 | -12.78 |
| Within 0.5 marks (%) | 81.48 | 81.48 | 90.00 | +8.52 |
| Mean absolute error (marks) | 0.24 | 0.26 | 0.25 | +0.01 |
| Mean mark difference | 0.17 | 0.19 | -0.25 | -0.42 |
| Incorrect full credit | 1.00 | 1.00 | 0.00 | -1.00 |
| Zero-mark accuracy (%) | 100.00 | 100.00 | 83.33 | -16.67 |
| Invalid responses | 0.00 | 0.00 | 6.00 | +6.00 |
| Provider failures | 0.00 | 0.00 | 1.00 | +1.00 |
| Median latency (s) | 54.20 | 55.30 | 88.98 | +34.78 |
| p95 latency (s) | 79.84 | 69.98 | 114.54 | +34.70 |

Percent differences are percentage points. The benchmark agreement metrics use numeric marks, including blank responses skipped as zero. Latency includes failed requests and excludes blank responses.

## Comparable cases

20 cases have numeric marks in both runs. On that subset, exact agreement is 80.00% for v1 and 65.00% for v2. MAE is 0.17 for v1 and 0.25 for v2.

Across all 27 cases attempted by both runs, treating missing proposals as failures, exact agreement is 77.78% for v1 and 48.15% for v2.

## Domain comparison

| Domain | V1 within 0.5 (%) | V2 within 0.5 (%) | V1 MAE | V2 MAE | V2 scored / cases |
|---|---:|---:|---:|---:|---:|
| APIs and technical fundamentals | 100.00 | 100.00 | 0.00 | 0.00 | 2/3 |
| AS2 connectivity | 100.00 | 100.00 | 0.00 | 0.17 | 3/3 |
| DSV architecture | 100.00 | 100.00 | 0.17 | 0.25 | 2/3 |
| EDI acknowledgments | 66.67 | 100.00 | 0.33 | 0.25 | 2/3 |
| ESB and standard maps | 100.00 | 100.00 | 0.00 | 0.25 | 2/3 |
| IBM ACE and integration concepts | 66.67 | 100.00 | 0.33 | 0.00 | 3/3 |
| Lightwell rules and identities | 66.67 | 100.00 | 0.33 | 0.25 | 2/3 |
| SFTP connectivity | 100.00 | 50.00 | 0.00 | 0.75 | 2/3 |
| X12 and EDIFACT | 33.33 | 50.00 | 1.00 | 0.50 | 2/3 |

## Case changes

| ID | Category | Reference | V1 marks | V2 marks | Outcome |
|---|---|---:|---:|---:|---|
| 1-1 | Fully correct | 4.00 | 4.00 | 3.00 | Worsened |
| 1-2 | Correct but incomplete | 2.00 | 3.00 | 2.00 | Improved |
| 1-3 | Contradictory answer | 1.00 | 3.00 | — | invalid_provider_response |
| 2-1 | Very short answer | 1.00 | 1.00 | 0.50 | Worsened |
| 2-3 | Detailed but partially incorrect answer | 3.00 | 4.00 | — | provider_unreachable |
| 3-2 | Missing important technical details | 2.00 | 2.00 | 1.50 | Worsened |
| 4-1 | Fully correct | 4.00 | 4.00 | — | invalid_provider_response |
| 4-2 | Partially correct | 2.00 | 2.00 | 0.50 | Worsened |
| 5-2 | Partially correct | 1.50 | 2.00 | 1.00 | Same absolute error |
| 5-3 | Technically incorrect | 0.00 | 0.00 | — | invalid_provider_response |
| 6-2 | Correct but incomplete | 2.00 | 2.00 | — | invalid_provider_response |
| 6-3 | Very short answer | 1.00 | 1.00 | 0.50 | Worsened |
| 7-1 | Fully correct | 4.00 | 4.00 | — | invalid_provider_response |
| 7-2 | Contradictory answer | 1.00 | 2.00 | 0.50 | Improved |
| 8-2 | Detailed but partially incorrect answer | 3.00 | 2.00 | 3.00 | Improved |
| 9-3 | Partially correct | 2.00 | 2.00 | — | invalid_provider_response |

## Interpretation

V2 did not improve overall grading quality on this laptop. It returned valid proposals for 18 of 25 nonblank answers. It under-awarded on the shared scored cases, increased mean absolute error on that cohort, and took longer for both median and p95 inference. The absence of incorrect full-credit proposals is partly explained by the loss of coverage.

The ACE case recovered its reference score. The contradictory X12/EDIFACT and mixed 997 answers remained unresolved because the former failed validation and the latter timed out. The next experiment should simplify the model response and record which validation rule rejected each synthetic result. A fixed, reviewer-approved rubric is another option for questions with ambiguous weights.

The three original problem cases are included above even when their marks did not change. A rejected or timed-out response cannot be treated as a correction. Criterion-level semantic judgments still come from the model. The backend enforces point bounds and zeros elements the model labels missing or contradicted.
