# Descriptive grading V1, V2 and V3 comparison

**Decision: keep V1 as the default.** V3 returned 18 of 25 required proposals. On the 20 cases with scores from both V1 and V3, including two blanks, both versions have 80% exact agreement and 0.225 MAE. V3 corrected the mixed IBM ACE case but under-awarded an API partial answer by the same amount. The original X12/EDIFACT contradiction still scored 3 against a reference of 1. The mixed 997 answer and all four nonblank zero-reference cases had no valid V3 proposal. Faster inference did not compensate for the loss of coverage.

All versions use the same 27 synthetic cases and `qwen3:4b-instruct-2507-q4_K_M`. Dataset SHA-256 `f97310acde1926da9838928972d64b9cc39f0161ded2c961aac769ee253bfd8c`. V3 ran sequentially with a 120-second timeout and the existing 4,096-token context.

| Metric | V1 | V2 | V3 |
|---|---|---|---|
| Valid proposals | 25 / 25 | 18 / 25 | 18 / 25 |
| Exact agreement, numeric (%) | 77.78 | 65.00 | 80.00 |
| Within 0.5, numeric (%) | 81.48 | 90.00 | 85.00 |
| Exact agreement, all cases (%) | 77.78 | 48.15 | 59.26 |
| Within 0.5, all cases (%) | 81.48 | 66.67 | 62.96 |
| MAE, numeric | 0.24 | 0.25 | 0.23 |
| Mean mark difference, numeric | 0.17 | -0.25 | 0.13 |
| Incorrect full-credit proposals | 1.00 | 0.00 | 0.00 |
| Zero-mark accuracy, all zero cases (%) | 100.00 | 83.33 | 33.33 |
| Invalid responses | 0.00 | 6.00 | 7.00 |
| Provider failures | 0.00 | 1.00 | 0.00 |
| Median wall time (s) | 54.20 | 88.98 | 37.30 |
| p95 wall time (s) | 79.84 | 114.54 | 69.84 |
| Median generated tokens (with telemetry) | Unavailable | Unavailable | 138.00 |
| Median model generation time (s, with telemetry) | Unavailable | Unavailable | 30.79 |

The numeric denominators include two blank cases scored zero by policy. All-case agreement counts missing proposals as failures. MAE and signed bias use numeric scores because failed replies have no mark. Wall time includes failures. Token and generation medians use completed responses with Ollama telemetry, including invalid replies when telemetry was returned.

## Implementation and historical evidence

| Property | V1 | V2 | V3 |
|---|---|---|---|
| Instruction characters (excluding rubric and answer) | 645 | 1,241 | 535 |
| Private response shape | Seven fields with nested criterion explanations | Five fields with nested scored elements | Six flat fields with short evidence |
| Mark calculation | Model total checked against question maximum and half-mark grid | Backend sums validated allocations and zeros missing or contradicted elements | Model total validated in half marks, with a half-mark full-credit reduction if the reply reports a missing concept or error |
| Contradiction handling | General prompt instruction | Element-level zero when the model labels a contradiction | Explicit missing-versus-error guidance and full-credit check |

V1 and V2 saved runs contain neither token telemetry nor detailed validation reasons. Their generic invalid replies cannot be retroactively attributed to a specific validation rule. A V2 timeout was recorded at about 120.5 seconds.

## Matched telemetry sample

The historical aggregates cannot be compared on token count. This single-case replay uses the contradictory X12/EDIFACT case (1-3) and the same model, dataset question and timeout. The V3 row comes from the main run.

| Version | Generated tokens | Generation seconds | Proposal |
|---|---:|---:|---|
| V1 replay | 264 | 69.89 | 2.00 |
| V2 replay | 441 | 109.01 | Rejected, proposal validation |
| V3 benchmark | 176 | 47.34 | 3.00 |

The V2 replay narrows this specific rejection to the proposal validation stage. It does not establish why each historical response failed. A V3 replay of zero-reference case 2-2 was rejected with `invalid_evidence` after splitting the original `invalid_mark_or_text_type` code into individual field diagnostics. This identifies the failing field for that replay only. It does not imply that the other six rejections failed for the same reason.

## Contradiction and mixed-claim cases

| ID | Reference | V1 | V2 | V3 |
|---|---|---|---|---|
| 1-3 | 1.00 | 3.00 | invalid_provider_response | 3.00 |
| 2-3 | 3.00 | 4.00 | provider_unreachable | invalid_mark_or_text_type |
| 7-2 | 1.00 | 2.00 | 0.50 | invalid_mark_or_text_type |
| 8-2 | 3.00 | 2.00 | 3.00 | 3.00 |

## V3 rejection diagnostics

- `invalid_mark_or_text_type` — 7

## Individual cases

| ID | Reference | V1 | V2 | V3 | V3 relative to V1 |
|---|---|---|---|---|---|
| 1-1 | 4.00 | 4.00 | 3.00 | 4.00 | Same absolute error |
| 1-2 | 2.00 | 3.00 | 2.00 | 3.00 | Same absolute error |
| 1-3 | 1.00 | 3.00 | invalid_provider_response | 3.00 | Same absolute error |
| 2-1 | 1.00 | 1.00 | 0.50 | 1.00 | Same absolute error |
| 2-2 | 0.00 | 0.00 | 0.00 | invalid_provider_response | No proposal |
| 2-3 | 3.00 | 4.00 | provider_unreachable | invalid_provider_response | No proposal |
| 3-1 | 4.00 | 4.00 | 4.00 | 4.00 | Same absolute error |
| 3-2 | 2.00 | 2.00 | 1.50 | 2.00 | Same absolute error |
| 3-3 | 0.00 | 0.00 | 0.00 | invalid_provider_response | No proposal |
| 4-1 | 4.00 | 4.00 | invalid_provider_response | 4.00 | Same absolute error |
| 4-2 | 2.00 | 2.00 | 0.50 | 2.00 | Same absolute error |
| 4-3 | 0.00 | 0.00 | 0.00 | 0.00 | Same absolute error |
| 5-1 | 4.00 | 4.00 | 4.00 | 4.00 | Same absolute error |
| 5-2 | 1.50 | 2.00 | 1.00 | 2.00 | Same absolute error |
| 5-3 | 0.00 | 0.00 | invalid_provider_response | invalid_provider_response | No proposal |
| 6-1 | 4.00 | 4.00 | 4.00 | 4.00 | Same absolute error |
| 6-2 | 2.00 | 2.00 | invalid_provider_response | 2.00 | Same absolute error |
| 6-3 | 1.00 | 1.00 | 0.50 | 1.00 | Same absolute error |
| 7-1 | 4.00 | 4.00 | invalid_provider_response | invalid_provider_response | No proposal |
| 7-2 | 1.00 | 2.00 | 0.50 | invalid_provider_response | No proposal |
| 7-3 | 2.00 | 2.00 | 2.00 | 2.00 | Same absolute error |
| 8-1 | 4.00 | 4.00 | 4.00 | 4.00 | Same absolute error |
| 8-2 | 3.00 | 2.00 | 3.00 | 3.00 | Improved |
| 8-3 | 0.00 | 0.00 | 0.00 | 0.00 | Same absolute error |
| 9-1 | 4.00 | 4.00 | 4.00 | 4.00 | Same absolute error |
| 9-2 | 0.00 | 0.00 | 0.00 | invalid_provider_response | No proposal |
| 9-3 | 2.00 | 2.00 | invalid_provider_response | 1.00 | Worsened |
