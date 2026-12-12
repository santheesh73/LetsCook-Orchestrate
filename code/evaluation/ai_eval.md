# AI judge evaluation

Judge model differs from the text model. The judge scores only; it never edits output.
Gold = 37 worked plans; mutants = 3 code-made corruptions per plan (numbers swapped, pending to confirmed, missing ask).
A dimension is trusted only at detection >= 0.9 and false alarms <= 0.1; otherwise it is **advisory**.

| dimension | detection | mutants | false alarm | status |
|---|---|---|---|---|
| ask_coverage | 0.08 | 37 | 0.89 | advisory |
| faithfulness | 0.27 | 48 | 0.57 | advisory |
| decision_explanation | n/a (no mutant targets it) | 0 | 0.84 | advisory |
| comparison_level | n/a (no mutant targets it) | 0 | 0.19 | advisory |
| test_design | n/a (no mutant targets it) | 0 | 0.16 | advisory |
| creative_grounding | n/a (no mutant targets it) | 0 | 0.08 | advisory |
| client_usefulness | n/a (no mutant targets it) | 0 | 0.95 | advisory |

Pairwise vs the worked plans (both orders; order-inconsistent counts as tie): ours 1, worked 34, tie 2.

## Scored set (60 cases, even stride over case order)

| dimension | mean score (0-2) | cases below 2 |
|---|---|---|
| ask_coverage | 1.12 | 51 |
| faithfulness | 1.13 | 51 |
| decision_explanation | 1.28 | 43 |
| comparison_level | 1.53 | 14 |
| test_design | 1.72 | 16 |
| creative_grounding | 1.47 | 18 |
| client_usefulness | 1.25 | 45 |

These are notes. Deterministic verifier verdicts stay primary.
