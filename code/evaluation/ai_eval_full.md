# AI eval, full run (judge model gpt-6.2-sol; raw verdicts before human adjudication)

## samples: 34 PASS / 3 FAIL of 37 rows

| check | rows flagged |
|---|---|
| ask_coverage | 1 |
| number_binding | 2 |
| status_honesty | 0 |
| causal_overreach | 0 |

Flagged rows:

- case_15 · number_binding: "19.23%"
- case_34 · ask_coverage: [decision] Say what to fund or book, where, and for how much.
- case_636 · number_binding: "$50"

## scored: 486 PASS / 14 FAIL of 500 rows

| check | rows flagged |
|---|---|
| ask_coverage | 5 |
| number_binding | 6 |
| status_honesty | 4 |
| causal_overreach | 0 |

Flagged rows:

- case_59 · number_binding: "$135 (ad_102 block)"
- case_71 · ask_coverage: [decision] Say what to fund or book, where, and for how much.
- case_101 · status_honesty: flag raised
- case_182 · number_binding: "$60"
- case_245 · number_binding: "$150"
- case_247 · ask_coverage: [block_values] State each complete block's projected outcomes and value, and which block wins.
- case_293 · status_honesty: flag raised
- case_343 · number_binding: "$160"
- case_442 · status_honesty: flag raised
- case_446 · number_binding: "$54"
- case_470 · ask_coverage: [block_values] State each complete block's projected outcomes and value, and which block wins.
- case_518 · number_binding: "$160"
- case_638 · ask_coverage: [decision] Say what to fund or book, where, and for how much.
- case_642 · ask_coverage: [worst_case] State the worst-case failure count and whether the cohort can still pass the limit.
- case_642 · status_honesty: flag raised

## Pairwise vs worked plans (37 samples): ours 3, worked 32, tie 2

## Human adjudication of every flagged row (read against the request and the records)

| row | check | verdict | why |
|---|---|---|---|
| sample case_15 | number_binding "19.23%" | false alarm | ad_64's eligibility rejection rate; the judge's ledger lists only primary and secondary values |
| sample case_34 | ask_coverage (decision) | **real, partial** | nothing is booked (matches the worked plan), but the rationale gives a generic reason ("no ad passed the checks") instead of the request's own reason, and omits the per-100 CTA numbers and timestamp the worked plan states |
| sample case_636 | number_binding "$50" | false alarm | test cost = 2 arms × $25, computed by code; not in the judge's ledger |
| case_59, 245, 343, 518 | number_binding (block price) | false alarm | $135 / $150 / $160 are block prices stated in the request |
| case_182 "$60", case_446 "$54" | number_binding (test cost) | false alarm | 2 × $24 + $12 fee = $60; 2 × $27 = $54 |
| case_71, case_638 | ask_coverage (decision) | false alarm on the ask, **real on wording** | the row says nothing is booked and why; the fit reason is printed as "visual: no verified quote", which a reader cannot use |
| case_101 | status_honesty | false alarm on status, **real on wording** | nothing contradicts the ledger, but the fit reason repeats "visual: no verified quote" twice |
| case_247, case_470 | ask_coverage (block values) | false alarm | each block's projection and value and the winner are stated |
| case_293, case_442 | status_honesty | false alarm | menu counts are labelled as the plan's own projections |
| case_642 | ask_coverage + status_honesty | false alarm | worst-case count and the pass verdict are stated ("worst-case rate is 2% of 100, which meets the 2% limit; can tolerate 2 more failures") |

After adjudication: samples 36 of 37 clean (1 partial miss), scored 500 of 500 free of number, status and causal defects; 3 scored rows (71, 101, 638) have an unreadable fit reason. The largest real gap is usefulness: the worked plans win 32 of 37 pairings (ours 3: case_01, case_02, case_04 or case_11/case_19 as ties).
Cost of this run: $0.57 (213 paid gpt-6.2-sol calls; the rest replayed from cache).
