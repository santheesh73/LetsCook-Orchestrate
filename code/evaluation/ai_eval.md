# AI judge evaluation (decomposed checks)

The holistic judge failed calibration (8% missing-ask and 27% number/status detection; false alarms 0.57 to 0.95). It was replaced by one focused yes/no question per call with the facts supplied: ask coverage (numbered asks from the scanner), number binding (ledger incl. place names), status honesty (ledger statuses), causal overreach (allowed conclusion level), plus a pairwise usefulness check in both orders.
The judge model (gpt-6.2-sol) differs from the text model (gpt-6.1-sol). The judge scores only; it never edits output.

Gold = the 37 worked plans. Mutants are made by code: numbers swapped between ads, pending turned into confirmed, a causal overclaim appended, and the answer to a scanner-detected ask removed. Detection = a mutant gets strictly more findings than its unmutated worked plan. False alarm = a worked plan gets any finding.
A check is **trusted** only at detection >= 0.9, false alarms <= 0.1 and at least 10 mutants; otherwise it is **advisory**.

| check | detection | mutants | false alarms | status |
|---|---|---|---|---|
| ask_coverage | 1.00 | 7 | 0.11 (4/37) | advisory |
| number_binding | 0.82 | 11 | 0.00 (0/37) | advisory |
| status_honesty | 1.00 | 2 | 0.00 (0/37) | advisory (n < 10) |
| causal_overreach | 1.00 | 37 | 0.00 (0/37) | trusted |

Caveat: the check prompts were adjusted once after reading false alarms on these same worked plans, so the rates are optimistic for any new data. Mutant counts for ask coverage and status honesty are small.

## Pairwise usefulness vs the worked plans (37 samples, both orders, order-inconsistent = tie)

- Before R2-2 (direct-answer rationales): ours 1, worked 34, tie 2
- After R2-2: ours 2, worked 33, tie 2
- After, questions asking a calculator that never appears in scored questions (per-$100, share of, cushion, largest tolerable count): ours 1, worked 7, tie 0; all other samples: ours 1, worked 26, tie 2.

The worked plans still win almost every pairing. The judge's stated reasons cluster on question-specific answers the worked plans give (a next-dollar check, pooled counts, a per-dollar ratio, who leads on a named ask) and on counts behind each figure.

## Scored set notes (60 cases, even stride over case order)

| check | cases flagged | mean findings per case |
|---|---|---|
| ask_coverage | 4 | 0.07 |
| number_binding | 1 | 0.02 |
| status_honesty | 2 | 0.03 |
| causal_overreach | 0 | 0.00 |

These are notes only; advisory checks can be wrong. Deterministic verifier verdicts stay primary.
