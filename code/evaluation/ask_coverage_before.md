# Ask coverage on all 500 scored rows (judge yes/no per scanner ask)

| family | asks | judged missed | miss rate |
|---|---|---|---|
| propose_test | 111 | 29 | 26.1% |
| block_values | 20 | 2 | 10.0% |
| worst_case | 2 | 2 | 100.0% |
| copy_change | 1 | 1 | 100.0% |
| decision | 500 | 0 | 0.0% |
| peer | 19 | 0 | 0.0% |
| conditional_test | 20 | 0 | 0.0% |
| creative_brief | 1 | 0 | 0.0% |
| copy_sentence | 1 | 0 | 0.0% |
| **all** | 675 | 34 | 5.0% |

## Missed asks

| case_id | family | ask | judge quote |
|---|---|---|---|
| case_100 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_121 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_122 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_143 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | The proposed test varies only the creative element. |
| case_153 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_210 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |
| case_224 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_232 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |
| case_235 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "creative_recommendations_json": "[]", "comparisons_json": "[]" |
| case_247 | block_values | State each complete block's projected outcomes and value, and which block wins. | ad_131 in scope_451: its $53 block projects 12 outcomes (floor(53 × 140 ÷ 590.1)). ad_132 in scope_4 |
| case_260 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "creative_recommendations_json": "[]", "comparisons_json": "[]" |
| case_263 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "creative_recommendations_json": "[]", "comparisons_json": "[]" |
| case_264 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_313 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_319 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_366 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |
| case_374 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"] |
| case_401 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_402 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | The proposed test varies only the creative element. |
| case_406 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |
| case_414 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_432 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "creative_recommendations_json": "[]", "comparisons_json": "[]" |
| case_446 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_465 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_470 | block_values | State each complete block's projected outcomes and value, and which block wins. | ad_101 in scope_564: its $135 block projects 19 outcomes (floor(135 × 144 ÷ 988.47)), so net value ( |
| case_515 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | The proposed test varies only the creative element. |
| case_525 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |
| case_533 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_570 | copy_change | Recommend a wording change citing the ad's line. | The ad line is “Order in the Starbucks app and choose a pickup time at a participating store.” The r |
| case_592 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_631 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). | "varied":["creative element"],"held_fixed":["audience","placement","offer","CTA","spend per arm"],"d |
| case_642 | worst_case | State the worst-case failure count and whether the cohort can still pass the lim | Best-case rate is 0% and worst-case rate is 2% of 100, which meets the 2% limit; the option can tole |
| case_643 | worst_case | State the worst-case failure count and whether the cohort can still pass the lim | Best-case rate is 1% and worst-case rate is 3% of 100, which misses the 2% limit |
| case_83 | propose_test | Propose an A/B test (one varied element, held-fixed items, a decision rule). |  |

## Hand check of 10 flagged asks (Round 3 step 2)

Checked case_100, case_143, case_210, case_235, case_260, case_263, case_432, case_247, case_470, case_642 against their question and row.
Result: 0 real misses, 10 false alarms. case_100/143: the proposed test is in comparisons_json and named in the rationale.
case_210/235/260/263/432: the question's follow-up test is conditional on a settled zero; the row says no test is recommended because the count is pending (correct); the family "propose_test" is raised by the phrase "the test" and double-counts the conditional rule.
case_247/470/642: every block value, net value, best/worst case and tolerance is in the rationale. Across all 34 flags, the same patterns appear (24 test rows that show the test, 5 conditional, 2 block, 2 worst-case, 1 copy). case_570 (copy change) is in creative_recommendations_json but not the rationale: a wording gap, not a content miss.
Fix step: nothing to fix, no real misses. Calculator step: only 2 of the 9 regex hits (case_642, case_643) ask a calculator; both rows state best case, worst case and tolerable failures. The other 7 match "one more block" or "minimum share", which are not calculators.
