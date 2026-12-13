# AI eval, full run (judge model gpt-6.2-sol; raw verdicts before human adjudication)

## samples: 32 PASS / 5 FAIL of 37 rows

| check | rows flagged |
|---|---|
| ask_coverage | 1 |
| number_binding | 4 |
| status_honesty | 0 |
| causal_overreach | 0 |

Flagged rows:

- case_06 · number_binding: "$86"; "$2.84"; "$54"; "19"; "20%"
- case_08 · number_binding: "$82"; "$3.40"; "$51"; "15"; "$6.42"
- case_15 · number_binding: "19.23%"
- case_34 · ask_coverage: [decision] Say what to fund or book, where, and for how much.
- case_636 · number_binding: "$50"

## scored: 485 PASS / 15 FAIL of 500 rows

| check | rows flagged |
|---|---|
| ask_coverage | 6 |
| number_binding | 7 |
| status_honesty | 3 |
| causal_overreach | 0 |

Flagged rows:

- case_59 · number_binding: "$135 (ad_102 block)"
- case_182 · number_binding: "$60"
- case_219 · number_binding: "$880.16 (arm_02 spend)"
- case_245 · number_binding: "$150"
- case_246 · ask_coverage: [decision] Say what to fund or book, where, and for how much.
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
- case_643 · ask_coverage: [worst_case] State the worst-case failure count and whether the cohort can still pass the limit.

## Pairwise vs worked plans (37 samples): ours 3, worked 32, tie 2

## Human adjudication (final round, run before the last lead-wording fix)

Judge model gpt-6.2-sol, raw: samples 32 PASS / 5 FAIL, scored 485 PASS / 15 FAIL, pairwise ours 3 / worked 32 / tie 2. Every flag was read by hand.
- number_binding, all false alarms: judge lacks block prices and computed test costs — verified correct by hand (case_59, 245, 343, 518 block prices; case_182 2 x $24 + $12 = $60; case_446 2 x $27 = $54; sample case_636 2 x $25 = $50; sample case_15 is an eligibility rate). Samples case_06 and case_08: their rationale text is unchanged from the previous run, and every flagged value matches decision_metrics_json (judge variance). case_219: both arms really spent $880.16.
- status_honesty (293, 442, 642): false alarms; menu counts are labelled projections, and the worst case is stated honestly.
- ask_coverage: 247 and 470 state every block's value and the winner; 642 and 643 state the worst-case rate against the 2% limit; 246 and 638 say nothing is booked and why; sample case_34 now states its real reason, the 5.28 vs 0.71 per 100 numbers and the 00:04 timestamp, but the judge still wants a "where and how much" for a row that books nothing. All false alarms.
- Fixed by this round: case_71 and case_101 (unreadable fit reason) no longer flagged.
- Real defect found and fixed after this run: the comparison lead read "completed test X shows arm_01 shows ..."; now "completed test X found that ...".
After adjudication: 0 real number, status or causal defects in 537 rows. Remaining real gap: usefulness vs the worked plans (pairwise 3 / 32 / 2).
