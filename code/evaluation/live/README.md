# Raw evidence for the live evaluation and the R4 noise run

These are the files behind `code/evaluation/live_eval.md` and `code/evaluation/noise.md`, kept so the numbers can be re-checked.
The run was made before the R2 reconstruction (live model calls, empty cache) unless noted.

| File | What it is |
|---|---|
| `samples_A.csv`, `samples_B.csv` (+ `.log`) | the 37 worked-plan requests, two cold live runs |
| `scored_A.csv`, `scored_B.csv` (+ `.log`) | 63 scored requests, two cold live runs |
| `adapter.json`, `adapter.log` | the live compiler's reading of the 50 residual rule clauses |
| `noise_cold_samples.csv` | the R4 cold rerun of the 37 samples with every reconstructed stage live (`noise.md`) |

Compare any pair with `python3 -I code/tools/compare_samples.py <file>` (samples) or by diffing the allocation, unallocated and
decision-metric columns. The banked full outputs are not committed; their hashes are in `code/evaluation/banks.md`.
