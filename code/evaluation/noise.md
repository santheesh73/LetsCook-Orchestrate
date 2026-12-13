# Noise run on the 37 worked plans (R4)

Cold rerun: fresh cache directory (`LETSCOOK_CACHE_DIR`), parse, investigate and write all live, 6 workers, wall time 353 s. Compared with the banked `bank-v1` sample output.

| Column group | Rows changed (of 37) |
|---|---|
| allocations, unallocated, decision metrics, evidence refs | 0 |
| creative_recommendations_json (reworded reasons) | 2 |
| comparisons_json (reworded findings) | 1 |
| rationale (reworded text) | 34 |

Per-column accuracy against the worked plans is identical for both runs (`score.py` output diffs to nothing). Noise is therefore in wording only; every number and decision is stable. Flags in the cold run: 3 write calls hit the model's output limit (HTTP 400 "max_tokens"); the run now treats that like an empty answer and retries with a larger budget (tests/test_llm.py).
The code that ran was the bank-v1 code; the later evidence-refs fix was not in it.
