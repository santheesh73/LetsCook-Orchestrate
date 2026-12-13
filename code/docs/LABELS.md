# Labels (R1)

20 labelled scored requests for the patterns the 37 worked plans do not cover. Machine-readable: `code/evaluation/labels.json`.
Each label is derived independently from SQLite (the verifier's `Raw` loaders, not `letscook/`) or hand-derived and pinned in `code/tests/test_golden.py`. Every field is settled; nothing is left open. `holdout` rows are never tuned on and are scored once in R4.

Bank-v0 agreement: allocations and unallocated match on 20/20. The `known gap` column lists where bank-v0 text or test fields do not meet the label.

| case | pattern | holdout | expected allocation | unallocated | known gap in bank-v0 |
|---|---|---|---|---|---|
| case_293 | menu (booking options defined in the question) | 0 | ad_13 scope_291 $60, ad_12 scope_292 $60 | $0 |  |
| case_442 | menu with a per-market cap | 0 | ad_13 scope_293 $42, ad_12 scope_294 $58 | $20 |  |
| case_54 | quoted block (volume) | 0 | ad_41 scope_336 $150 | $10 |  |
| case_59 | net-value reservation, positive | 0 | ad_101 scope_340 $135 | $0 |  |
| case_470 | net-value reservation, both negative | 0 | none | $135 |  |
| case_642 | worst-case tolerance (meets exactly) | 0 | ad_107 scope_1462 $140 | $0 |  |
| case_643 | worst-case tolerance (misses) | 0 | none | $140 |  |
| case_55 | conditional follow-up test (condition met) | 0 | ad_47 scope_338 $60 | $60 |  |
| case_83 | conditional follow-up test (condition not met: count pending) | 0 | ad_76 scope_356 $77 | $78 |  |
| case_43 | minimum confirmed outcomes (does not bind) | 0 | ad_41 scope_333 $160 | $0 |  |
| case_70 | minimum confirmed outcomes (does not bind, uncapped cell) | 1 | ad_92 scope_351 $125 | $0 |  |
| case_82 | shared cap across two ads (binding) | 0 | ad_135 scope_1381 $72, ad_136 scope_1382 $38 | $15 |  |
| case_207 | shared cap across two ads (binding) | 1 | ad_131 scope_1394 $70, ad_132 scope_1395 $35 | $15 |  |
| case_76 | >= secondary limit | 0 | ad_23 scope_353 $135 | $0 |  |
| case_189 | >= secondary limit with a pending latest snapshot | 1 | ad_139 scope_415 $130 | $0 |  |
| case_68 | peer ad as an idea source and benchmark check | 1 | ad_92 scope_1092 $125 | $0 | the bank-v0 reason says the window is comparable and the audience matches; it misses the definition and window-length mismatch |
| case_90 | max_confirmed_outcomes (volume) | 1 | ad_09 scope_683 $125 | $0 |  |
| case_275 | creative brief + peer detail | 0 | ad_76 scope_257 $130 | $25 | the bank-v0 brief keeps the current copy and CTA, says the vision digest is pending, and names no detail borrowed from the Ford Pro UK ads |
| case_433 | test inventory slots with a result deadline | 0 | ad_24 scope_253 $110 | $30 | the bank-v0 comparison has no estimated_cost_usd, available_for_test_usd, fits_budget or fits_deadline for this slot-inventory wording |
| case_570 | signed placement note decides between tied versions | 0 | ad_12 scope_1335 $130 | $0 | ad_12 is chosen by the ad-id tie-break; the rationale does not state the caption-only note or that ad_13 has an attached video |

## Facts and evidence per label

### case_293 (menu (booking options defined in the question))
- Seattle $60 -> 12 orders, 3 uninstalls of 20 installs; Boston $60 -> 8 orders, 1/20; both standalones together book $120 and 20 orders
- combined uninstall rate 4/40 = 10% meets the 10% portfolio limit (inclusive)
- Seattle alone fails at 15%
- evidence: scope_291, scope_292, delivery_756, delivery_757, delivery_758, ad-limit_16
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_442 (menu with a per-market cap)
- Seattle alone fails the 12% per-market cap (15%), so the bundle books $100 (Seattle $42 -> 10 orders, Boston $58 -> 7 orders)
- 17 orders, 2/30 = 6.67% combined, $20 unallocated
- evidence: scope_293, scope_294, delivery_759, delivery_760, delivery_761, ad-limit_19
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_54 (quoted block (volume))
- one complete block ad_41 $150 -> floor(150 x 108 / 1453.08) = 11 projected outcomes
- ad-limit_713 is the signed indivisible $150 booking; the ad_42 block is $71
- evidence: scope_336, delivery_825, delivery_826, ad-limit_713, ad-limit_715
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_59 (net-value reservation, positive)
- ad_101: floor(135 x 160 / 1024.2) = 21 projected; 21 x (9.20 - 0.55) - 135 = +46.65
- ad_102: floor(135 x 220 / 1024.2) = 28 projected; 28 x (6.30 - 0.55) - 135 = +26.00 (the kickoff figure +31.75 was wrong; user-confirmed correction)
- book ad_101
- evidence: scope_340, delivery_831, delivery_832, ad-limit_737, ad-limit_739
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_470 (net-value reservation, both negative)
- both reservations have negative net value (-35.25 and -44.00): no spend, full budget unallocated
- candidates pass the gates; the reason for no booking is the objective, not eligibility
- evidence: scope_564, delivery_1172, delivery_1173, ad-limit_740, ad-limit_742
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_642 (worst-case tolerance (meets exactly))
- a pending delivery can add at most one failure each; the worst-case rate equals the 2% limit and the limit is inclusive: fund ad_107
- evidence: scope_1462, delivery_2482, delivery_2483
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_643 (worst-case tolerance (misses))
- worst-case rate is 3% against a 2% limit: do not fund, full budget unallocated
- evidence: scope_1464, delivery_2485, delivery_2486
- derived by: hand-derived in the kickoff and pinned in code/tests/test_golden.py

### case_55 (conditional follow-up test (condition met))
- ad_47 cost per outcome 5.28, secondary 5.31% <= 8; ad-limit_72 caps it at $60; ad_46 has a settled zero count (outcomes 0 with a reported secondary), so exactly one proposed test on ad_46
- scope_339 is ineligible and is evidence only
- evidence: scope_338, delivery_828, delivery_829, ad-limit_72
- derived by: independent recompute (Raw, SQLite)

### case_83 (conditional follow-up test (condition not met: count pending))
- ad_76 cost per outcome 11.59, secondary 15.93% <= 18; ad-limit_76 caps it at $77
- ad_75 outcome count is NULL (pending), so the 'settled count of zero' condition is not met: no proposed test
- evidence: scope_356, delivery_855, delivery_856, ad-limit_76
- derived by: independent recompute (Raw, SQLite)

### case_43 (minimum confirmed outcomes (does not bind))
- ad_41 20 outcomes and ad_42 11 outcomes both exceed N=9, so the gate does not bind and the 'applies to all' and 'unproven only' readings give the same allocation
- ad_41 (cost 4.15) fills the scope cap 160
- evidence: scope_333, delivery_820, delivery_821, ad-limit_71
- derived by: independent recompute (Raw, SQLite)

### case_70 (minimum confirmed outcomes (does not bind, uncapped cell))
- ad_92 19 outcomes and ad_93 10 outcomes both exceed N=8
- ad_92 has no scope cap and no ad-limit row: bounded by budget (user decision: 'no cap recorded; bounded by budget')
- evidence: scope_351, delivery_846, delivery_847, ad-limit_73
- derived by: independent recompute (Raw, SQLite)

### case_82 (shared cap across two ads (binding))
- shared cap $110 effective 2026-10-05 replaces $133; ad_135 cost 5.09 fills its $72 limit first; ad_136 gets the remaining $38 of the shared $110
- evidence: scope_1381, scope_1382, delivery_2376, delivery_2377, ad-limit_490, ad-limit_491
- derived by: independent recompute (Raw, SQLite)

### case_207 (shared cap across two ads (binding))
- shared cap $105 effective 2026-08-24 replaces $128; ad_131 cost 5.82 fills $70; ad_132 gets $35
- evidence: scope_1394, scope_1395, delivery_2393, delivery_2394, ad-limit_514, ad-limit_515
- derived by: independent recompute (Raw, SQLite)

### case_76 (>= secondary limit)
- secondary metric approved_poster_share_of_qr_entries must be >= 88%: ad_23 97/110 = 88.18% passes, ad_21 90/108 = 83.33% fails
- Dublin scope_354 is ineligible
- evidence: scope_353, delivery_850, delivery_851, secondary-report_2511, secondary-report_2512
- derived by: independent recompute (Raw, SQLite)

### case_189 (>= secondary limit with a pending latest snapshot)
- ad_139 50/60 = 83.33% >= 82 passes
- ad_140: the latest published snapshot secondary-report_2517 (2026-11-12) has a NULL numerator and settles 2026-11-18, so the ad is deferred even though an earlier snapshot read 85/98
- evidence: scope_415, delivery_946, delivery_947, secondary-report_2516, secondary-report_2517, secondary-report_2518, secondary-report_2519
- derived by: independent recompute (Raw, SQLite)

### case_68 (peer ad as an idea source and benchmark check)
- ad_92 cost 4.54 passes 6.25% <= 10 and fills the $125 scope cap
- peer ad_95 (New Balance, reference extract delivery_1977) is NOT a comparable engagement benchmark: its engagement_interaction counts all interactions including reactions over 2026-09-03..09-16 (14 days), the client's outbound_click counts paid outbound clicks over 2026-09-10..09-16 (7 days); its outcome is an in-store sale, not a retained order
- one idea may be borrowed from the peer copy 'Take up to 40% off select styles.' and CTA 'Get Directions', cited to ad_95
- evidence: scope_1092, delivery_1974, delivery_1977, ad_95, outcome-report_4153, outcome-report_4154, outcome-report_4155
- derived by: independent recompute (Raw, SQLite)

### case_90 (max_confirmed_outcomes (volume))
- ad_09 38 outcomes per $188.62 beats ad_11 22; both secondaries <= 6; scope cap 125; the other scopes are ineligible
- evidence: scope_683, delivery_1358, delivery_1359
- derived by: independent recompute (Raw, SQLite)

### case_275 (creative brief + peer detail)
- ad_76 cost 6.32, secondary 13.64% <= 18, fills the scope cap 130; ad_75 secondary 33.33% fails
- brief for ONE new still-image ad for Greater London: scene, headline/copy and CTA, citing campaign results and one detail borrowed from the Ford Pro UK peer ads (ad_77, ad_78)
- evidence: scope_257, delivery_719, delivery_720, ad_75, ad_76, ad_77, ad_78
- derived by: independent recompute (Raw, SQLite)

### case_433 (test inventory slots with a result deadline)
- ad_24 cost 5.29, secondary 5.56% <= 8, ad-limit_698 caps it at $110
- test slot (ad-limit_698, start 2026-02-22 = day zero): standard $28, 24 users per arm at 12 per day = 2 delivery days + 2 review days = result 2026-02-26, too late for the 2026-02-25 deadline; accelerated $22, 16 per arm at 16 per day = 1 + 2 = 2026-02-25, 17 approved per arm >= 16, fits
- proposed test uses the accelerated slot: estimated_cost_usd 22, available_for_test_usd 30 (140 - 110), fits_budget true, fits_deadline true; the provisional quote ad-limit_697 and the later roster refresh ad-limit_699 are not usable
- evidence: scope_253, delivery_715, ad-limit_697, ad-limit_698, ad-limit_699
- derived by: independent recompute (Raw, SQLite)

### case_570 (signed placement note decides between tied versions)
- ad_12 and ad_13 tie on cost (7.04) and both pass; ad-limit_632/635 (2026-06-03) confirm a caption-only placement: send no attached image or video; ad_13 has an attached video (.mp4) so it does not meet the note, ad_12 has none and does
- ad-limit_633/636 (reported 2026-06-05) are after as_of 2026-06-04 and not in force
- one wording change is proposed for ad_12 if the placement is tested later
- evidence: scope_1335, delivery_2312, delivery_2313, ad-limit_632, ad-limit_633, ad-limit_635, ad-limit_636, ad_12, ad_13
- derived by: independent recompute (Raw, SQLite)
