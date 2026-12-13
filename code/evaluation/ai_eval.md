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

## Judge run on all 500 scored rows (2026-12-13, `judge.py scored 500`, model `gpt-6.2-sol`, ~$1.9)

Raw: 472 of 500 rows (94.4%) clean on all four checks. Flagged: ask_coverage 15 rows, number_binding 8, status_honesty 6, causal_overreach 0 (27 distinct rows). All 27 were read by hand against the question, the row and the records:

| check | flagged | real | false alarm, and why |
|---|---|---|---|
| ask_coverage | 15 | 1 (case_570: the wording change is a placeholder) | 10 rows: the scanner turns "Recommend a follow-up test for ad_X **only if** the settled count is zero" into a test ask; the rows correctly recommend none because the count is pending. 2 block rows (247, 470) state every block value. 642 states the worst-case rate and the tolerance. 71 says nothing is booked. |
| number_binding | 8 | 0 | The judge's ledger has no reservation block prices ($125, $150, $160 are block prices stated in the question). |
| status_honesty | 6 | 0 | 281 and 482 call a final settled count of zero "settled" (the report is final, count 0); 293 and 442 label menu counts as projections; 101 and 642 contradict nothing in the ledger. |
| causal_overreach | 0 | 0 | trusted check, no finding |

After adjudication, 499 of 500 rows are free of judge-detected defects. The judge's precision on this run is low (1 real of 28 flagged), as the calibration already warned for the advisory checks. Real gap found: 9 creative recommendations carry the placeholder "Test one rewritten version of this line" instead of a concrete wording (1 of them answers an explicit "suggest one wording change").

### After the fixes (same day, `judge.py scored 500` again)
Judge fixes: a conditional test ask ("only if the settled count is zero") is answered by a test or by saying none is recommended; the ledger lists the amounts the request states and marks a final count of 0. Output fix: D-23 (concrete replacement lines on 9 rows). Result: 484 of 500 rows clean (96.8%), ask_coverage 5, number_binding 8, status_honesty 4, causal_overreach 0. Read by hand, every remaining flag is a false alarm (nothing-booked decisions in 71 and 638, block values in 247 and 470, worst-case in 642, request-stated block prices and test costs in the number flags, projected menu counts in 293 and 442). No real defect is left that the judge can see.
