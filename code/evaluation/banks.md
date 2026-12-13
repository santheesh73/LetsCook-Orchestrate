# Banked outputs (tags are local; `banked/` is git-excluded by design)

| Bank | Commit | `output.csv` md5 | What changed from the previous bank |
|---|---|---|---|
| bank-v0 | `edfb6d9` | `2470a543da5df010062774c31532877c` | rules-only baseline before the reconstruction |
| bank-v1 | `2749b22` | `28c2ea13576423e68b34e247e3ee1618` | R3: first full run with every stage live |
| bank-v2 | `9cf6881` | `1c485ad7811b6de54f933bbe9e51ac82` | R4: citations now name the request and every eligible scope |
| bank-v3 | (this commit) | `b9eb12b522c7fe5c6eba2686a5609728` | isolated attribution verified from the catalog; 12 comparison and rationale texts change |

Allocations, unallocated amounts and decision metrics are identical in all banks (checked column by column against bank-v0).
The current `output.csv` equals bank-v3. To check: `md5sum output.csv` after `python3 code/main.py` with the cache present.
