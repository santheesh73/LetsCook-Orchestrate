# Evaluation report

Input: `output.csv` vs `marketing_requests.csv`. Verifier shares no code with `letscook/`.

Contract checks: PASS

Ask coverage by family (each detected ask must be answered by a matching field):

| ask family | asked | covered |
|---|---|---|
| conditional_test | 20 | 20 |
| copy_change | 1 | 1 |
| propose_test | 111 | 111 |
| peer | 19 | 19 |
| testable_sentence | 0 | 0 |
| creative_brief | 1 | 1 |
| block_values | 20 | 20 |
| worst_case | 2 | 2 |
| copy_sentence | 1 | 1 |

Verdicts: PASS 431 | WARN 69 | FAIL 0

Reason codes on WARN rows (a row can carry several): W-FIT 55 · W-FIT-NOSPEND 7 · W-FIT-UNSTABLE 1 · W-CAP 5 · W-PARSE 3 · W-GAP 3

| code | rows | meaning |
|---|---|---|
| W-FIT | 55 | the funded creative rests on the model's placement-fit judgement (code verified each quote) |
| W-FIT-NOSPEND | 7 | nothing is booked because no candidate was verified to fit the placement requirement |
| W-FIT-UNSTABLE | 1 | the placement-fit runs disagreed with no safe majority, so the scope fails closed and nothing is booked |
| W-CAP | 5 | the investigate loop hit its step cap (the completeness guard opened what the decision needs) |
| W-PARSE | 3 | a parse dispute between the model and the scanner was settled by policy |
| W-GAP | 3 | a documented gap in code/docs/EXCEPTIONS.md applies |

WARN means the row passes every code check (contract, budget, eligibility, caps, cutoff, citations, optimality, placement fit) but rests on model judgement or a documented gap, so it deserves a human look first. PASS means no such dependency. FAIL means a hard violation.

| case_id | verdict | reasons |
|---|---|---|
| case_36 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_37 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_38 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_41 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_43 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_44 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_46 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_47 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_48 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_49 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_50 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_52 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 20 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_54 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_55 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_57 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_58 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_59 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_60 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_61 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 2 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_62 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_63 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_64 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_65 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_67 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_68 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_70 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_71 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_72 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_73 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_74 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_75 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; W-GAP: EX-5/EX-11: FIT found no verified match for the ownership-breakdown visual, so nothing is booked; ad_54 is the expected compliant ad; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), as |
| case_76 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_77 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_78 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_80 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_81 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_82 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_83 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_85 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_86 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_87 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_88 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_89 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_90 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_91 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_93 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_94 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_99 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_100 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_101 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_102 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_103 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_106 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_107 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_109 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_111 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_112 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_113 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_114 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_115 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_116 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_117 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_118 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_119 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_121 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_122 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_123 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_124 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_126 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_127 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_128 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_129 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_131 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_132 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_133 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_134 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_135 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_138 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_139 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_140 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_141 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_142 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_143 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_145 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_147 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_148 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_149 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_150 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_151 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_152 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_153 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_155 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_156 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_157 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_158 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_160 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_161 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_162 | WARN | W-GAP: EX-11: FIT returned no facets; the compliant ad is funded through the secondary-headroom tie-break, not the requirement; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_164 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_165 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_166 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_168 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_169 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_170 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_171 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_172 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_173 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_175 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_176 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_177 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_178 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_179 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_180 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_182 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_183 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_184 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_188 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_189 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_190 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_191 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_192 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_193 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_195 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_196 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_197 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_198 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_199 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_200 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_201 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_202 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_205 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_207 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_208 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_209 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_210 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_211 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_212 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_213 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_214 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_215 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_216 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_217 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_218 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_219 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 18 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_221 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_222 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_224 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_225 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_226 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_227 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_228 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_229 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_231 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_232 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_233 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_234 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_235 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_236 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_237 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_238 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_240 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_241 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_242 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_243 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_244 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_245 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_246 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_247 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_249 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_250 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_251 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_253 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_254 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_255 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_256 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_257 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_258 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_260 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_261 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_263 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_264 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_265 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_266 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_267 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_268 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_270 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_272 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_273 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_274 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_275 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_276 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_277 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_281 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_282 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_283 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_285 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_287 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_288 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_289 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_290 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_291 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_293 | WARN | W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 4 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_294 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_295 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_296 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_297 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_298 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_299 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_300 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_302 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_303 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_304 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_305 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_306 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_307 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_308 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_309 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_311 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_312 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_313 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_314 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_315 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_316 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_317 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_318 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_319 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_320 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_322 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_323 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_325 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_326 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_327 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_328 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_329 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_330 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_331 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_332 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_333 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_334 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_335 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_336 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_337 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_339 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_340 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_342 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_343 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_346 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_347 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_348 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_349 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_350 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_351 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_352 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_353 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_354 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_355 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_358 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_359 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_360 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_361 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_362 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_364 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_365 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_366 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_367 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_370 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_371 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_372 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_374 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_375 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_376 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_377 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_378 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_379 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_380 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_382 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_383 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_384 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_385 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_386 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_387 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_388 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_389 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_390 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_391 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_392 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_393 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_394 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_395 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_396 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_397 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_398 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_399 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_400 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_401 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_402 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_404 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_406 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_407 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_408 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_409 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_411 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_412 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_413 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_414 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_415 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_416 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_417 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_418 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_419 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_421 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_422 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_423 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_424 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_425 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_426 | WARN | W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_427 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_429 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_430 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_431 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_432 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_433 | WARN | W-GAP: EX-8: signed slot inventory: no test cost, available-budget or deadline fields; checked: budget identity, eligibility and caps, re-derivation of 1 metric entries, optimality, 7 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_434 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_435 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_436 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_437 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_438 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_440 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_441 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_442 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 4 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_443 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_444 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_446 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_447 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_448 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_449 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_450 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_451 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_452 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_453 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_454 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_455 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_456 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_457 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 23 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_458 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_459 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_460 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_461 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_462 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_463 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_464 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_465 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_466 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_467 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_468 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_469 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_470 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_471 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_472 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_473 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_474 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_477 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_479 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_480 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_481 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_482 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_483 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_484 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_485 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_486 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_487 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_488 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_490 | WARN | W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_491 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_492 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_494 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_495 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_497 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_498 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_499 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_500 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_501 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_502 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_503 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_505 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_507 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_510 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_512 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_513 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_514 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_515 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_516 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_517 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_518 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_519 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_520 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_521 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_522 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_523 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_525 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_526 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_528 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_529 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_531 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_532 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_533 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_534 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_535 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_536 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_537 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_538 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_539 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_541 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 18 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_542 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_543 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_544 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_545 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_546 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_547 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_548 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_550 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_551 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_552 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_553 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_554 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_555 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_556 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_557 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_559 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_561 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_562 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_565 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_567 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_568 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_569 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_570 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_571 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_572 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_573 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_574 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_575 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_576 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_577 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_578 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_579 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_580 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_581 | WARN | W-FIT-UNSTABLE: placement fit not stable across 3 runs; nothing booked; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_582 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_584 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_585 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_586 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_587 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_588 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_589 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_590 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_591 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_592 | WARN | W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_593 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_595 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_596 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_597 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_598 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_599 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_600 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_601 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_602 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_603 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_604 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_605 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_606 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_607 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_608 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_609 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_610 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_611 | PASS | checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_612 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_613 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_614 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_617 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_618 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_619 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_620 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_621 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_622 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_624 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_625 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_626 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_627 | WARN | W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_628 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_629 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_631 | PASS | checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s) |
| case_632 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_634 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_635 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_638 | WARN | W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |
| case_639 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_640 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_641 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_642 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s) |
| case_643 | PASS | checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s) |

## AI judge notes (advisory; deterministic verdicts above stay primary)

Decomposed judge checks on 500 scored cases (see ai_eval.md for calibration; only calibrated checks are trusted).

| case_id | ask_coverage (unanswered asks) | number_binding | status_honesty | causal_overreach |
|---|---|---|---|---|
| case_101 | 0 | 0 | 1 | 0 |
| case_107 | 0 | 5 | 0 | 0 |
| case_111 | 0 | 7 | 0 | 0 |
| case_182 | 0 | 1 | 0 | 0 |
| case_245 | 0 | 1 | 0 | 0 |
| case_247 | 1 | 0 | 0 | 0 |
| case_293 | 0 | 0 | 1 | 0 |
| case_343 | 0 | 1 | 0 | 0 |
| case_442 | 0 | 0 | 1 | 0 |
| case_446 | 0 | 1 | 0 | 0 |
| case_470 | 1 | 0 | 0 | 0 |
| case_518 | 0 | 1 | 0 | 0 |
| case_59 | 0 | 1 | 0 | 0 |
| case_638 | 1 | 0 | 0 | 0 |
| case_642 | 1 | 0 | 1 | 0 |
| case_71 | 1 | 0 | 0 | 0 |

## Sample scores (37 worked plans, `score.py`)

See `python3 -I code/evaluation/score.py --vs code/evaluation/baselines/bank-v0.json`; allocations 37/37, unallocated 37/37, decision-metric entries 270/270 on the last run.

## Holdout (scored once, allocations and unallocated only): 5/5

## Fixes tried

Fixes tried, including ones replaced or not run (no git commit was reverted; these are designs that failed their own gate and were changed):
- Parse facets `mode`, `max_bookings`, `allow_partial` disputed separately: the model and scanner disagreed inconsistently. Replaced by one composite `booking` facet (S4).
- The model read "one more block" (net value, divisible) as complete blocks and changed 6 allocations. Fixed by defining complete blocks in the parse and resolve prompts; final diff 0 rows (S4).
- One holistic AI judge: detected 8% of missing asks and 27% of number/status errors. Replaced by decomposed binary checks, each trusted only at 0.9 detection and 0.1 false alarms (R2-3).
- Wording calls with a 300-token output budget returned empty answers on some drafts. Replaced by one retry with a larger budget, then a flag (S7, R3, R4).
- A step cap of 8 left 3 rows unfinished (case_237, case_557, case_595); kept as flagged rows (EX-6) rather than raising the cap.
- `PARSE_CONFLICT_POLICY` experiment: not run, it cannot meet its keep rule (DECISIONS D-15).
- Investigation findings feeding the planner: rejected; they stay advisory so a model verdict cannot move money (EX-4).


## Case reports (Evidence / Reasoning / Decision)

### case_36: PASS
**Evidence** cited 8 records (case_36, scope_1379, outcome-report_4980, outcome-report_4982, secondary-report_2383, secondary-report_2384, ...); model-opened 7, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_1379 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_37: PASS
**Evidence** cited 14 records (case_37, scope_655, scope_656, outcome-report_2768, outcome-report_2770, outcome-report_2772, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_98 in scope_655 $65, ad_98 in scope_656 $35; $30 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_38: PASS
**Evidence** cited 8 records (case_38, scope_329, outcome-report_1628, outcome-report_1630, secondary-report_883, secondary-report_884, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 1 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_329 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_41: PASS
**Evidence** cited 8 records (case_41, scope_140, outcome-report_1142, outcome-report_1144, secondary-report_633, secondary-report_634, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_147 in scope_140 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_43: PASS
**Evidence** cited 9 records (case_43, scope_333, outcome-report_1641, outcome-report_1643, secondary-report_889, secondary-report_890, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_333 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_44: PASS
**Evidence** cited 8 records (case_44, scope_1380, outcome-report_4984, outcome-report_4986, secondary-report_2385, secondary-report_2386, ...); model-opened 7, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_1380 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_46: PASS
**Evidence** cited 8 records (case_46, scope_1082, outcome-report_4120, outcome-report_4122, secondary-report_2029, secondary-report_2030, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_1082 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_47: PASS
**Evidence** cited 8 records (case_47, scope_177, outcome-report_1254, outcome-report_1256, secondary-report_691, secondary-report_692, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_162 in scope_177 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_48: PASS
**Evidence** cited 8 records (case_48, scope_173, outcome-report_1242, outcome-report_1244, secondary-report_685, secondary-report_686, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_160 in scope_173 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_49: PASS
**Evidence** cited 9 records (case_49, scope_666, scope_668, outcome-report_2811, outcome-report_2815, secondary-report_1404, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_666 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_50: WARN
**Evidence** cited 13 records (case_50, scope_287, scope_288, outcome-report_1499, outcome-report_1501, outcome-report_1503, ...); model-opened 15, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_287 $47; $119 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0

### case_52: PASS
**Evidence** cited 20 records (case_52, scope_191, outcome-report_1298, outcome-report_1298, outcome-report_1300, outcome-report_1300, ...); model-opened 19, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_191 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 20 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_54: PASS
**Evidence** cited 10 records (case_54, scope_336, outcome-report_1653, outcome-report_1654, secondary-report_894, secondary-report_895, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_41 in scope_336 $150; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_55: PASS
**Evidence** cited 10 records (case_55, scope_338, ad_46, outcome-report_1659, outcome-report_1661, secondary-report_897, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_338 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_57: PASS
**Evidence** cited 8 records (case_57, scope_1085, outcome-report_4128, outcome-report_4130, secondary-report_2032, secondary-report_2033, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_1085 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_58: PASS
**Evidence** cited 21 records (case_58, scope_241, outcome-report_1450, outcome-report_1450, outcome-report_5213, outcome-report_5213, ...); model-opened 15, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_241 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_59: PASS
**Evidence** cited 10 records (case_59, scope_340, outcome-report_1666, outcome-report_1668, secondary-report_900, secondary-report_901, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_101 in scope_340 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_60: PASS
**Evidence** cited 9 records (case_60, scope_342, scope_343, outcome-report_1673, outcome-report_1675, secondary-report_903, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_343 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_61: WARN
**Evidence** cited 8 records (case_61, scope_1087, outcome-report_4136, outcome-report_4138, secondary-report_2035, secondary-report_2036, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $140 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 2 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimalit

### case_62: PASS
**Evidence** cited 11 records (case_62, scope_674, scope_675, outcome-report_2833, outcome-report_2835, secondary-report_1414, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_136 in scope_675 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_63: PASS
**Evidence** cited 10 records (case_63, scope_345, outcome-report_1681, outcome-report_1682, secondary-report_906, secondary-report_907, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_28 in scope_345 $131; $14 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_64: WARN
**Evidence** cited 8 records (case_64, scope_1089, outcome-report_4142, outcome-report_4144, secondary-report_2038, secondary-report_2039, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_132 in scope_1089 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_65: PASS
**Evidence** cited 8 records (case_65, scope_347, outcome-report_1686, outcome-report_1688, secondary-report_909, secondary-report_910, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_347 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_67: PASS
**Evidence** cited 8 records (case_67, scope_349, outcome-report_1695, outcome-report_1696, secondary-report_912, secondary-report_913, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_349 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_68: PASS
**Evidence** cited 9 records (case_68, scope_1092, ad_95, outcome-report_4148, outcome-report_4150, secondary-report_2041, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_1092 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_70: PASS
**Evidence** cited 9 records (case_70, scope_351, outcome-report_1701, outcome-report_1703, secondary-report_915, secondary-report_916, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_351 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_71: WARN
**Evidence** cited 19 records (case_71, scope_1094, outcome-report_5234, outcome-report_5234, outcome-report_5235, outcome-report_5235, ...); model-opened 19, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $150 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimalit

### case_72: PASS
**Evidence** cited 9 records (case_72, scope_1097, ad_91, outcome-report_4163, outcome-report_4165, secondary-report_2047, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_1097 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_73: PASS
**Evidence** cited 8 records (case_73, scope_1100, outcome-report_4172, outcome-report_4174, secondary-report_2050, secondary-report_2051, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_1100 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_74: PASS
**Evidence** cited 9 records (case_74, scope_352, outcome-report_1706, outcome-report_1708, secondary-report_917, secondary-report_918, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_352 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_75: WARN
**Evidence** cited 10 records (case_75, scope_1102, outcome-report_4180, outcome-report_4182, secondary-report_2053, secondary-report_2054, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $130 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; W-GAP: EX-5/EX-11: FIT found no verified match for the ownership-breakdown visual, so nothin

### case_76: PASS
**Evidence** cited 8 records (case_76, scope_353, outcome-report_1710, outcome-report_1712, secondary-report_2511, secondary-report_2512, ...); model-opened 9, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_23 in scope_353 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_77: PASS
**Evidence** cited 8 records (case_77, scope_167, outcome-report_1224, outcome-report_1226, secondary-report_675, secondary-report_676, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_158 in scope_167 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_78: WARN
**Evidence** cited 17 records (case_78, scope_1104, outcome-report_5270, outcome-report_5270, outcome-report_5271, outcome-report_5271, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_219 in scope_1104 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_80: PASS
**Evidence** cited 15 records (case_80, scope_221, outcome-report_1388, outcome-report_1388, outcome-report_1390, outcome-report_1390, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_178 in scope_221 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_81: PASS
**Evidence** cited 9 records (case_81, scope_355, outcome-report_1718, outcome-report_1720, secondary-report_922, secondary-report_923, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_355 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_82: PASS
**Evidence** cited 12 records (case_82, scope_1381, scope_1382, ad_135, outcome-report_4988, outcome-report_4990, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_1381 $72, ad_136 in scope_1382 $38; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_83: PASS
**Evidence** cited 9 records (case_83, scope_356, outcome-report_1723, outcome-report_1724, secondary-report_924, secondary-report_925, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_356 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_85: PASS
**Evidence** cited 15 records (case_85, scope_213, outcome-report_1364, outcome-report_1364, outcome-report_1366, outcome-report_1366, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_213 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_86: WARN
**Evidence** cited 19 records (case_86, scope_1106, outcome-report_5250, outcome-report_5250, outcome-report_5251, outcome-report_5251, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_208 in scope_1106 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_87: PASS
**Evidence** cited 9 records (case_87, scope_360, outcome-report_1737, outcome-report_1738, secondary-report_930, secondary-report_931, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_12 in scope_360 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_88: PASS
**Evidence** cited 13 records (case_88, scope_289, scope_290, outcome-report_1505, outcome-report_1507, outcome-report_1509, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_289 $81, ad_05 in scope_290 $68; $17 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_89: PASS
**Evidence** cited 15 records (case_89, scope_154, outcome-report_1184, outcome-report_1184, outcome-report_1186, outcome-report_1186, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_154 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_90: PASS
**Evidence** cited 8 records (case_90, scope_683, outcome-report_2861, outcome-report_2863, secondary-report_1427, secondary-report_1428, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_683 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_91: PASS
**Evidence** cited 13 records (case_91, scope_313, scope_314, outcome-report_1577, outcome-report_1579, outcome-report_1581, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_313 $83, ad_61 in scope_314 $64; $27 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_93: WARN
**Evidence** cited 17 records (case_93, scope_1108, outcome-report_5262, outcome-report_5262, outcome-report_5263, outcome-report_5263, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_214 in scope_1108 $155; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_94: PASS
**Evidence** cited 9 records (case_94, scope_690, scope_692, outcome-report_2887, outcome-report_2891, secondary-report_1440, ...); model-opened 10, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_692 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_99: PASS
**Evidence** cited 8 records (case_99, scope_1111, outcome-report_4204, outcome-report_4206, secondary-report_2065, secondary-report_2066, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_1111 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_100: PASS
**Evidence** cited 15 records (case_100, scope_1383, scope_1384, ad_127, outcome-report_4992, outcome-report_4994, ...); model-opened 16, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_1383 $95, ad_128 in scope_1384 $65; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_101: WARN
**Evidence** cited 10 records (case_101, scope_1113, outcome-report_4213, outcome-report_4215, secondary-report_2068, secondary-report_2069, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_1113 $135; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0

### case_102: PASS
**Evidence** cited 9 records (case_102, scope_361, outcome-report_1742, outcome-report_1744, secondary-report_932, secondary-report_933, ...); model-opened 8, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 4 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_361 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_103: WARN
**Evidence** cited 10 records (case_103, scope_1115, outcome-report_4219, outcome-report_4221, secondary-report_2071, secondary-report_2072, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_1115 $108; $22 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0

### case_106: PASS
**Evidence** cited 9 records (case_106, scope_1118, ad_122, outcome-report_4225, outcome-report_4227, secondary-report_2074, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1118 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_107: PASS
**Evidence** cited 22 records (case_107, scope_160, ad_156, outcome-report_1202, outcome-report_1202, outcome-report_1204, ...); model-opened 17, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_156 in scope_160 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_109: PASS
**Evidence** cited 9 records (case_109, scope_366, outcome-report_1760, outcome-report_1762, secondary-report_940, secondary-report_941, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_366 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_111: PASS
**Evidence** cited 8 records (case_111, scope_370, outcome-report_1774, outcome-report_1776, secondary-report_946, secondary-report_947, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_140 in scope_370 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_112: PASS
**Evidence** cited 8 records (case_112, scope_204, outcome-report_1336, outcome-report_1338, secondary-report_734, secondary-report_735, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_172 in scope_204 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_113: PASS
**Evidence** cited 13 records (case_113, scope_311, scope_312, outcome-report_1571, outcome-report_1573, outcome-report_1575, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_311 $45, ad_61 in scope_312 $64; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_114: PASS
**Evidence** cited 9 records (case_114, scope_372, outcome-report_1781, outcome-report_1783, secondary-report_949, secondary-report_950, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_372 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_115: PASS
**Evidence** cited 11 records (case_115, scope_704, scope_705, outcome-report_2930, outcome-report_2932, secondary-report_1460, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_704 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_116: PASS
**Evidence** cited 9 records (case_116, scope_373, scope_374, outcome-report_1785, outcome-report_1787, secondary-report_951, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_373 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_117: PASS
**Evidence** cited 15 records (case_117, scope_706, scope_707, outcome-report_2934, outcome-report_2936, outcome-report_2938, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_706 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_118: PASS
**Evidence** cited 9 records (case_118, scope_376, outcome-report_1792, outcome-report_1793, secondary-report_954, secondary-report_955, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_38 in scope_376 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_119: PASS
**Evidence** cited 10 records (case_119, scope_377, ad_54, outcome-report_1797, outcome-report_1799, secondary-report_956, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_377 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_121: PASS
**Evidence** cited 14 records (case_121, scope_319, scope_320, ad_93, outcome-report_1595, outcome-report_1597, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_319 $52, ad_93 in scope_320 $70; $62 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_122: PASS
**Evidence** cited 14 records (case_122, scope_325, scope_326, ad_101, outcome-report_1613, outcome-report_1615, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_325 $68, ad_101 in scope_326 $71; $37 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_123: PASS
**Evidence** cited 8 records (case_123, scope_217, outcome-report_1376, outcome-report_1378, secondary-report_755, secondary-report_756, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_176 in scope_217 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_124: PASS
**Evidence** cited 10 records (case_124, scope_381, ad_113, outcome-report_1811, outcome-report_1813, secondary-report_962, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_114 in scope_381 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_126: WARN
**Evidence** cited 19 records (case_126, scope_1120, outcome-report_5230, outcome-report_5230, outcome-report_5231, outcome-report_5231, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse model_only; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_199 in scope_1120 $145; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_127: WARN
**Evidence** cited 19 records (case_127, scope_1122, outcome-report_5226, outcome-report_5226, outcome-report_5227, outcome-report_5227, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_197 in scope_1122 $145; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_128: PASS
**Evidence** cited 15 records (case_128, scope_133, outcome-report_1120, outcome-report_1120, outcome-report_1122, outcome-report_1122, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_133 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_129: PASS
**Evidence** cited 9 records (case_129, scope_383, outcome-report_1819, outcome-report_1820, secondary-report_965, secondary-report_966, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_25 in scope_383 $70; $70 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_131: PASS
**Evidence** cited 9 records (case_131, scope_1125, ad_10, outcome-report_4246, outcome-report_4248, secondary-report_2083, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_1125 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_132: WARN
**Evidence** cited 8 records (case_132, scope_1127, outcome-report_4255, outcome-report_4257, secondary-report_2086, secondary-report_2087, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_1127 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_133: PASS
**Evidence** cited 8 records (case_133, scope_1130, outcome-report_4261, outcome-report_4263, secondary-report_2089, secondary-report_2090, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_1130 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_134: PASS
**Evidence** cited 8 records (case_134, scope_142, outcome-report_1148, outcome-report_1150, secondary-report_636, secondary-report_637, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_148 in scope_142 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_135: PASS
**Evidence** cited 8 records (case_135, scope_384, outcome-report_1825, outcome-report_1826, secondary-report_967, secondary-report_968, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_384 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_138: PASS
**Evidence** cited 13 records (case_138, scope_295, scope_296, outcome-report_1523, outcome-report_1525, outcome-report_1527, ...); model-opened 14, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_295 $58, ad_23 in scope_296 $77; $46 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_139: PASS
**Evidence** cited 9 records (case_139, scope_386, outcome-report_1831, outcome-report_1832, secondary-report_970, secondary-report_971, ...); model-opened 8, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_42 in scope_386 $80; $80 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_140: PASS
**Evidence** cited 8 records (case_140, scope_1133, outcome-report_4270, outcome-report_4272, secondary-report_2092, secondary-report_2093, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_1133 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_141: PASS
**Evidence** cited 8 records (case_141, scope_387, outcome-report_1835, outcome-report_1837, secondary-report_972, secondary-report_973, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_101 in scope_387 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_142: PASS
**Evidence** cited 8 records (case_142, scope_1136, outcome-report_4279, outcome-report_4281, secondary-report_2095, secondary-report_2096, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_1136 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_143: PASS
**Evidence** cited 12 records (case_143, scope_1385, scope_1386, ad_113, outcome-report_4998, outcome-report_5000, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_1385 $82, ad_114 in scope_1386 $63; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_145: PASS
**Evidence** cited 10 records (case_145, scope_389, outcome-report_1843, outcome-report_1844, secondary-report_975, secondary-report_976, ...); model-opened 13, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_92 in scope_389 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_147: PASS
**Evidence** cited 8 records (case_147, scope_391, outcome-report_1848, outcome-report_1850, secondary-report_978, secondary-report_979, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_391 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_148: PASS
**Evidence** cited 11 records (case_148, scope_721, scope_722, outcome-report_2973, outcome-report_2975, secondary-report_1481, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_722 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_149: PASS
**Evidence** cited 9 records (case_149, scope_393, outcome-report_1855, outcome-report_1857, secondary-report_981, secondary-report_982, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_393 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_150: PASS
**Evidence** cited 14 records (case_150, scope_723, scope_724, outcome-report_2977, outcome-report_2979, outcome-report_2981, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_723 $62, ad_51 in scope_724 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_151: PASS
**Evidence** cited 8 records (case_151, scope_394, outcome-report_1859, outcome-report_1861, secondary-report_983, secondary-report_984, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_394 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_152: PASS
**Evidence** cited 8 records (case_152, scope_1139, outcome-report_4287, outcome-report_4289, secondary-report_2098, secondary-report_2099, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_1139 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_153: PASS
**Evidence** cited 14 records (case_153, scope_309, scope_310, ad_54, outcome-report_1565, outcome-report_1567, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 2 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_309 $80, ad_55 in scope_310 $73; $43 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_155: PASS
**Evidence** cited 8 records (case_155, scope_398, outcome-report_1872, outcome-report_1874, secondary-report_989, secondary-report_990, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_398 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_156: PASS
**Evidence** cited 14 records (case_156, scope_725, scope_726, outcome-report_2984, outcome-report_2986, outcome-report_2988, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_725 $62, ad_11 in scope_726 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_157: WARN
**Evidence** cited 8 records (case_157, scope_1141, outcome-report_4295, outcome-report_4297, secondary-report_2101, secondary-report_2102, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_98 in scope_1141 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_158: PASS
**Evidence** cited 8 records (case_158, scope_1387, outcome-report_5002, outcome-report_5004, secondary-report_2394, secondary-report_2395, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_1387 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_160: PASS
**Evidence** cited 9 records (case_160, scope_1144, ad_20, outcome-report_4301, outcome-report_4303, secondary-report_2104, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_1144 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_161: PASS
**Evidence** cited 22 records (case_161, scope_208, ad_92, outcome-report_1350, outcome-report_1350, outcome-report_1352, ...); model-opened 20, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_208 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_162: WARN
**Evidence** cited 10 records (case_162, scope_1146, outcome-report_4310, outcome-report_4312, secondary-report_2107, secondary-report_2108, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_1146 $155; $0 unallocated; verifier: W-GAP: EX-11: FIT returned no facets; the compliant ad is funded through the secondary-headroom tie-break, not the requirement; checked: budget identity, eligibility and caps, re-derivation of 2 metri

### case_164: PASS
**Evidence** cited 8 records (case_164, scope_400, outcome-report_1879, outcome-report_1881, secondary-report_992, secondary-report_993, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_400 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_165: PASS
**Evidence** cited 12 records (case_165, scope_1388, scope_1389, ad_135, outcome-report_5006, outcome-report_5008, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_1388 $72, ad_136 in scope_1389 $53; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_166: PASS
**Evidence** cited 8 records (case_166, scope_223, outcome-report_1394, outcome-report_1396, secondary-report_764, secondary-report_765, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_179 in scope_223 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_168: PASS
**Evidence** cited 10 records (case_168, scope_404, ad_28, outcome-report_1893, outcome-report_1895, secondary-report_998, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_29 in scope_404 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_169: PASS
**Evidence** cited 15 records (case_169, scope_732, scope_733, outcome-report_3007, outcome-report_3009, outcome-report_3011, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_733 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_170: PASS
**Evidence** cited 9 records (case_170, scope_1149, ad_110, outcome-report_4316, outcome-report_4318, secondary-report_2110, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_1149 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_171: WARN
**Evidence** cited 8 records (case_171, scope_1151, outcome-report_4325, outcome-report_4327, secondary-report_2113, secondary-report_2114, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_1151 $145; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_172: PASS
**Evidence** cited 10 records (case_172, scope_406, ad_75, outcome-report_1901, outcome-report_1903, secondary-report_1001, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_406 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_173: PASS
**Evidence** cited 8 records (case_173, scope_736, outcome-report_3023, outcome-report_3025, secondary-report_1505, secondary-report_1506, ...); model-opened 10, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_736 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_175: PASS
**Evidence** cited 8 records (case_175, scope_742, outcome-report_3047, outcome-report_3049, secondary-report_1517, secondary-report_1518, ...); model-opened 11, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_140 in scope_742 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_176: PASS
**Evidence** cited 9 records (case_176, scope_1154, ad_44, outcome-report_4331, outcome-report_4333, secondary-report_2116, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_1154 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_177: PASS
**Evidence** cited 9 records (case_177, scope_408, outcome-report_1909, outcome-report_1911, secondary-report_1004, secondary-report_1005, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_408 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_178: PASS
**Evidence** cited 15 records (case_178, scope_744, scope_745, outcome-report_3055, outcome-report_3057, outcome-report_3059, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_744 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_179: PASS
**Evidence** cited 8 records (case_179, scope_409, outcome-report_1913, outcome-report_1915, secondary-report_1006, secondary-report_1007, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_409 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_180: PASS
**Evidence** cited 8 records (case_180, scope_411, outcome-report_1919, outcome-report_1921, secondary-report_1009, secondary-report_1010, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_411 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_182: PASS
**Evidence** cited 14 records (case_182, scope_307, scope_308, ad_55, outcome-report_1559, outcome-report_1561, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_307 $60, ad_55 in scope_308 $73; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_183: PASS
**Evidence** cited 15 records (case_183, scope_749, scope_750, outcome-report_3074, outcome-report_3076, outcome-report_3078, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_749 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_184: PASS
**Evidence** cited 8 records (case_184, scope_196, outcome-report_1312, outcome-report_1314, secondary-report_721, secondary-report_722, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_169 in scope_196 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_188: WARN
**Evidence** cited 10 records (case_188, scope_1156, outcome-report_4340, outcome-report_4342, secondary-report_2119, secondary-report_2120, ...); model-opened 13, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_34 in scope_1156 $118; $32 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0

### case_189: PASS
**Evidence** cited 8 records (case_189, scope_415, outcome-report_1933, outcome-report_1934, secondary-report_2516, secondary-report_2517, ...); model-opened 11, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_415 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_190: PASS
**Evidence** cited 9 records (case_190, scope_1159, ad_105, outcome-report_4346, outcome-report_4348, secondary-report_2122, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_1159 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_191: PASS
**Evidence** cited 11 records (case_191, scope_756, scope_757, outcome-report_3097, outcome-report_3099, secondary-report_1541, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_118 in scope_757 $75; $75 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_192: WARN
**Evidence** cited 19 records (case_192, scope_1161, outcome-report_5236, outcome-report_5236, outcome-report_5237, outcome-report_5237, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $150 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimalit

### case_193: PASS
**Evidence** cited 9 records (case_193, scope_1164, ad_105, outcome-report_4360, outcome-report_4362, secondary-report_2128, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_1164 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_195: PASS
**Evidence** cited 15 records (case_195, scope_1390, scope_1391, ad_128, outcome-report_5010, outcome-report_5012, ...); model-opened 15, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_1390 $60, ad_128 in scope_1391 $90; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_196: PASS
**Evidence** cited 15 records (case_196, scope_198, outcome-report_1318, outcome-report_1318, outcome-report_1320, outcome-report_1320, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_170 in scope_198 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_197: PASS
**Evidence** cited 10 records (case_197, scope_417, outcome-report_1938, outcome-report_1940, secondary-report_1018, secondary-report_1019, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_76 in scope_417 $142; $13 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_198: PASS
**Evidence** cited 8 records (case_198, scope_1167, outcome-report_4368, outcome-report_4370, secondary-report_2131, secondary-report_2132, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_1167 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_199: PASS
**Evidence** cited 8 records (case_199, scope_419, outcome-report_1947, outcome-report_1948, secondary-report_1021, secondary-report_1022, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_419 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_200: PASS
**Evidence** cited 15 records (case_200, scope_200, outcome-report_1324, outcome-report_1324, outcome-report_1326, outcome-report_1326, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_200 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_201: PASS
**Evidence** cited 14 records (case_201, scope_760, scope_761, outcome-report_3105, outcome-report_3107, outcome-report_3109, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_760 $80, ad_42 in scope_761 $35; $45 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_202: PASS
**Evidence** cited 8 records (case_202, scope_421, outcome-report_1952, outcome-report_1954, secondary-report_1024, secondary-report_1025, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_421 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_205: PASS
**Evidence** cited 15 records (case_205, scope_1392, scope_1393, ad_63, outcome-report_5016, outcome-report_5018, ...); model-opened 15, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1392 $85, ad_64 in scope_1393 $55; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_207: PASS
**Evidence** cited 12 records (case_207, scope_1394, scope_1395, ad_131, outcome-report_5022, outcome-report_5024, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1394 $70, ad_132 in scope_1395 $35; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_208: PASS
**Evidence** cited 15 records (case_208, scope_766, scope_767, outcome-report_3123, outcome-report_3125, outcome-report_3127, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_766 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_209: PASS
**Evidence** cited 8 records (case_209, scope_425, outcome-report_1966, outcome-report_1968, secondary-report_2506, secondary-report_2508, ...); model-opened 10, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_425 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_210: PASS
**Evidence** cited 9 records (case_210, scope_427, outcome-report_1974, outcome-report_1975, secondary-report_1033, secondary-report_1034, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_136 in scope_427 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_211: PASS
**Evidence** cited 15 records (case_211, scope_769, scope_770, outcome-report_3135, outcome-report_3137, outcome-report_3139, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_770 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_212: PASS
**Evidence** cited 14 records (case_212, scope_772, scope_773, outcome-report_3147, outcome-report_3149, outcome-report_3151, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_772 $77, ad_124 in scope_773 $35; $43 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_213: PASS
**Evidence** cited 8 records (case_213, scope_774, outcome-report_3154, outcome-report_3156, secondary-report_1568, secondary-report_1569, ...); model-opened 22, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_774 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_214: PASS
**Evidence** cited 8 records (case_214, scope_778, outcome-report_3170, outcome-report_3172, secondary-report_1576, secondary-report_1577, ...); model-opened 9, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_86 in scope_778 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_215: PASS
**Evidence** cited 8 records (case_215, scope_781, outcome-report_3182, outcome-report_3184, secondary-report_1582, secondary-report_1583, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_82 in scope_781 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_216: WARN
**Evidence** cited 19 records (case_216, scope_1169, outcome-report_5222, outcome-report_5222, outcome-report_5223, outcome-report_5223, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_195 in scope_1169 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_217: PASS
**Evidence** cited 8 records (case_217, scope_1172, outcome-report_4383, outcome-report_4385, secondary-report_2137, secondary-report_2138, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1172 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_218: PASS
**Evidence** cited 8 records (case_218, scope_429, outcome-report_1981, outcome-report_1983, secondary-report_1036, secondary-report_1037, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_429 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_219: PASS
**Evidence** cited 18 records (case_219, scope_137, outcome-report_1134, outcome-report_1134, outcome-report_1136, outcome-report_1136, ...); model-opened 18, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_137 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 18 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_221: PASS
**Evidence** cited 12 records (case_221, scope_1396, scope_1397, ad_139, outcome-report_5026, outcome-report_5028, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_1396 $75, ad_140 in scope_1397 $40; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_222: PASS
**Evidence** cited 15 records (case_222, scope_171, outcome-report_1236, outcome-report_1236, outcome-report_1238, outcome-report_1238, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_171 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_224: PASS
**Evidence** cited 15 records (case_224, scope_1398, scope_1399, ad_98, outcome-report_5030, outcome-report_5032, ...); model-opened 12, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1398 $45, ad_98 in scope_1399 $75; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_225: PASS
**Evidence** cited 10 records (case_225, scope_431, scope_432, outcome-report_1988, outcome-report_1989, secondary-report_1039, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_432 $75; $75 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_226: PASS
**Evidence** cited 8 records (case_226, scope_433, outcome-report_1992, outcome-report_1994, secondary-report_1041, secondary-report_1042, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_433 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_227: PASS
**Evidence** cited 9 records (case_227, scope_435, outcome-report_1999, outcome-report_2000, secondary-report_1044, secondary-report_1045, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_435 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_228: WARN
**Evidence** cited 19 records (case_228, scope_1174, outcome-report_5232, outcome-report_5232, outcome-report_5233, outcome-report_5233, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse model_only; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_199 in scope_1174 $145; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_229: PASS
**Evidence** cited 9 records (case_229, scope_1177, ad_20, outcome-report_4397, outcome-report_4399, secondary-report_2143, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_1177 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_231: PASS
**Evidence** cited 8 records (case_231, scope_438, outcome-report_2010, outcome-report_2012, secondary-report_1049, secondary-report_1050, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_25 in scope_438 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_232: PASS
**Evidence** cited 9 records (case_232, scope_440, outcome-report_2017, outcome-report_2018, secondary-report_1052, secondary-report_1053, ...); model-opened 8, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 4 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_101 in scope_440 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_233: PASS
**Evidence** cited 14 records (case_233, scope_301, scope_302, ad_28, outcome-report_1541, outcome-report_1543, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_301 $96, ad_29 in scope_302 $75; $44 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_234: PASS
**Evidence** cited 15 records (case_234, scope_787, scope_788, outcome-report_3201, outcome-report_3203, outcome-report_3205, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_114 in scope_788 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_235: PASS
**Evidence** cited 9 records (case_235, scope_442, outcome-report_2025, outcome-report_2026, secondary-report_1055, secondary-report_1056, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_442 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_236: WARN
**Evidence** cited 12 records (case_236, scope_1179, outcome-report_4406, outcome-report_4408, secondary-report_2146, secondary-report_2147, ...); model-opened 17, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_1179 $105; $25 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1

### case_237: WARN
**Evidence** cited 12 records (case_237, scope_1181, outcome-report_4412, outcome-report_4414, secondary-report_2149, secondary-report_2150, ...); model-opened 13, code-opened 14 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 0 findings kept, 0 finding dropped, step cap hit; optimality greedy certificate: ok.
**Decision** ad_23 in scope_1181 $135; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of

### case_238: PASS
**Evidence** cited 9 records (case_238, scope_444, outcome-report_2033, outcome-report_2035, secondary-report_1058, secondary-report_1059, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 5 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_444 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_240: PASS
**Evidence** cited 8 records (case_240, scope_1184, outcome-report_4418, outcome-report_4420, secondary-report_2152, secondary-report_2153, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_1184 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_241: WARN
**Evidence** cited 17 records (case_241, scope_1186, outcome-report_5254, outcome-report_5254, outcome-report_5255, outcome-report_5255, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_211 in scope_1186 $140; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_242: WARN
**Evidence** cited 8 records (case_242, scope_1188, outcome-report_4433, outcome-report_4435, secondary-report_2158, secondary-report_2159, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1188 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_243: PASS
**Evidence** cited 8 records (case_243, scope_447, outcome-report_2043, outcome-report_2045, secondary-report_1063, secondary-report_1064, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_447 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_244: PASS
**Evidence** cited 8 records (case_244, scope_146, outcome-report_1160, outcome-report_1162, secondary-report_642, secondary-report_643, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_150 in scope_146 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_245: PASS
**Evidence** cited 10 records (case_245, scope_449, outcome-report_2051, outcome-report_2052, secondary-report_1066, secondary-report_1067, ...); model-opened 13, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_33 in scope_449 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_246: WARN
**Evidence** cited 19 records (case_246, scope_1190, outcome-report_5246, outcome-report_5246, outcome-report_5247, outcome-report_5247, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 0 findings kept, 0 finding dropped, step cap hit; optimality greedy certificate: ok.
**Decision** no spend; $125 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps

### case_247: PASS
**Evidence** cited 10 records (case_247, scope_451, outcome-report_2056, outcome-report_2058, secondary-report_1069, secondary-report_1070, ...); model-opened 11, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_132 in scope_451 $107; $13 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_249: WARN
**Evidence** cited 19 records (case_249, scope_792, outcome-report_5218, outcome-report_5218, outcome-report_5219, outcome-report_5219, ...); model-opened 20, code-opened 19 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_193 in scope_792 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_250: PASS
**Evidence** cited 8 records (case_250, scope_175, outcome-report_1248, outcome-report_1250, secondary-report_688, secondary-report_689, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_161 in scope_175 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_251: PASS
**Evidence** cited 15 records (case_251, scope_235, outcome-report_1430, outcome-report_1430, outcome-report_1432, outcome-report_1432, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_183 in scope_235 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_253: PASS
**Evidence** cited 9 records (case_253, scope_453, outcome-report_2064, outcome-report_2066, secondary-report_1072, secondary-report_1073, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_453 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_254: PASS
**Evidence** cited 9 records (case_254, scope_454, outcome-report_2069, outcome-report_2070, secondary-report_1074, secondary-report_1075, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_128 in scope_454 $80; $80 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_255: PASS
**Evidence** cited 8 records (case_255, scope_798, outcome-report_3240, outcome-report_3242, secondary-report_1610, secondary-report_1611, ...); model-opened 10, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_798 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_256: PASS
**Evidence** cited 14 records (case_256, scope_800, scope_801, outcome-report_3248, outcome-report_3250, outcome-report_3252, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_86 in scope_800 $60, ad_86 in scope_801 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_257: WARN
**Evidence** cited 8 records (case_257, scope_1192, outcome-report_4445, outcome-report_4447, secondary-report_2164, secondary-report_2165, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1192 $140; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_258: PASS
**Evidence** cited 14 records (case_258, scope_802, scope_803, outcome-report_3255, outcome-report_3257, outcome-report_3259, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_108 in scope_802 $70, ad_108 in scope_803 $35; $35 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_260: PASS
**Evidence** cited 9 records (case_260, scope_457, outcome-report_2081, outcome-report_2082, secondary-report_1079, secondary-report_1080, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_457 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_261: PASS
**Evidence** cited 14 records (case_261, scope_804, scope_805, outcome-report_3262, outcome-report_3264, outcome-report_3266, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_05 in scope_804 $60, ad_05 in scope_805 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_263: PASS
**Evidence** cited 9 records (case_263, scope_459, outcome-report_2089, outcome-report_2090, secondary-report_1082, secondary-report_1083, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 5 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_459 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_264: PASS
**Evidence** cited 12 records (case_264, scope_1400, scope_1401, ad_24, outcome-report_5036, outcome-report_5038, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_1400 $80, ad_25 in scope_1401 $60; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_265: PASS
**Evidence** cited 14 records (case_265, scope_808, scope_809, outcome-report_3276, outcome-report_3278, outcome-report_3280, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_808 $75, ad_34 in scope_809 $35; $40 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_266: PASS
**Evidence** cited 14 records (case_266, scope_810, scope_811, outcome-report_3283, outcome-report_3285, outcome-report_3287, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_810 $65, ad_55 in scope_811 $35; $30 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_267: WARN
**Evidence** cited 8 records (case_267, scope_1194, outcome-report_4451, outcome-report_4453, secondary-report_2167, secondary-report_2168, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_1194 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_268: WARN
**Evidence** cited 19 records (case_268, scope_1196, outcome-report_5238, outcome-report_5238, outcome-report_5239, outcome-report_5239, ...); model-opened 19, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 0 findings kept, 0 finding dropped, step cap hit; optimality greedy certificate: ok.
**Decision** ad_203 in scope_1196 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of

### case_270: PASS
**Evidence** cited 15 records (case_270, scope_812, scope_813, outcome-report_3290, outcome-report_3292, outcome-report_3294, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_812 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_272: PASS
**Evidence** cited 8 records (case_272, scope_463, outcome-report_2104, outcome-report_2105, secondary-report_1088, secondary-report_1089, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_463 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_273: PASS
**Evidence** cited 8 records (case_273, scope_1199, outcome-report_4463, outcome-report_4465, secondary-report_2173, secondary-report_2174, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_1199 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_274: PASS
**Evidence** cited 8 records (case_274, scope_1202, outcome-report_4472, outcome-report_4474, secondary-report_2176, secondary-report_2177, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_1202 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_275: PASS
**Evidence** cited 9 records (case_275, scope_257, ad_76, outcome-report_1494, outcome-report_1496, secondary-report_816, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_257 $130; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_276: WARN
**Evidence** cited 8 records (case_276, scope_1204, outcome-report_4480, outcome-report_4482, secondary-report_2179, secondary-report_2180, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_1204 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_277: PASS
**Evidence** cited 8 records (case_277, scope_1207, outcome-report_4486, outcome-report_4488, secondary-report_2182, secondary-report_2183, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_1207 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_281: PASS
**Evidence** cited 10 records (case_281, scope_469, ad_135, outcome-report_2123, outcome-report_2125, secondary-report_1097, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_136 in scope_469 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_282: PASS
**Evidence** cited 10 records (case_282, scope_471, outcome-report_2130, outcome-report_2132, secondary-report_1100, secondary-report_1101, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_34 in scope_471 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_283: PASS
**Evidence** cited 9 records (case_283, scope_1210, ad_44, outcome-report_4494, outcome-report_4496, secondary-report_2185, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_1210 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_285: PASS
**Evidence** cited 8 records (case_285, scope_1213, outcome-report_4503, outcome-report_4505, secondary-report_2188, secondary-report_2189, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_1213 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_287: PASS
**Evidence** cited 9 records (case_287, scope_1216, scope_1217, outcome-report_4511, outcome-report_4513, secondary-report_2191, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_1216 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_288: PASS
**Evidence** cited 8 records (case_288, scope_1220, outcome-report_4520, outcome-report_4522, secondary-report_2194, secondary-report_2195, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_1220 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_289: PASS
**Evidence** cited 15 records (case_289, scope_821, scope_822, outcome-report_3317, outcome-report_3319, outcome-report_3321, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_136 in scope_822 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_290: PASS
**Evidence** cited 11 records (case_290, scope_824, scope_825, outcome-report_3329, outcome-report_3331, secondary-report_1651, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_128 in scope_825 $80; $80 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_291: PASS
**Evidence** cited 10 records (case_291, scope_475, outcome-report_2143, outcome-report_2145, secondary-report_1106, secondary-report_1107, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_128 in scope_475 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_293: WARN
**Evidence** cited 4 records (case_293, scope_291, scope_292, ad-limit_16); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse resolved; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_12 in scope_292 $60, ad_13 in scope_291 $60; $0 unallocated; verifier: W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 4 citations, 0 comparison(s), 0 creative entry(ies), asks, clai

### case_294: PASS
**Evidence** cited 15 records (case_294, scope_150, outcome-report_1172, outcome-report_1172, outcome-report_1174, outcome-report_1174, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_152 in scope_150 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_295: PASS
**Evidence** cited 8 records (case_295, scope_828, outcome-report_3337, outcome-report_3339, secondary-report_1655, secondary-report_1656, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_828 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_296: PASS
**Evidence** cited 8 records (case_296, scope_1402, outcome-report_5040, outcome-report_5042, secondary-report_2413, secondary-report_2414, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_1402 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_297: PASS
**Evidence** cited 15 records (case_297, scope_831, scope_832, outcome-report_3349, outcome-report_3351, outcome-report_3353, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_831 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_298: PASS
**Evidence** cited 9 records (case_298, scope_477, outcome-report_2151, outcome-report_2152, secondary-report_1109, secondary-report_1110, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_34 in scope_477 $75; $75 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_299: PASS
**Evidence** cited 8 records (case_299, scope_478, outcome-report_2155, outcome-report_2157, secondary-report_1111, secondary-report_1112, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_478 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_300: PASS
**Evidence** cited 9 records (case_300, scope_1223, ad_110, outcome-report_4529, outcome-report_4531, secondary-report_2197, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_1223 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_302: PASS
**Evidence** cited 15 records (case_302, scope_229, outcome-report_1412, outcome-report_1412, outcome-report_1414, outcome-report_1414, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_229 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_303: WARN
**Evidence** cited 10 records (case_303, scope_1225, outcome-report_4538, outcome-report_4540, secondary-report_2200, secondary-report_2201, ...); model-opened 12, code-opened 8 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_1225 $150; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0

### case_304: WARN
**Evidence** cited 8 records (case_304, scope_1227, outcome-report_4544, outcome-report_4546, secondary-report_2203, secondary-report_2204, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_1227 $155; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_305: WARN
**Evidence** cited 17 records (case_305, scope_1229, outcome-report_5258, outcome-report_5258, outcome-report_5259, outcome-report_5259, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_213 in scope_1229 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_306: PASS
**Evidence** cited 8 records (case_306, scope_1232, outcome-report_4556, outcome-report_4558, secondary-report_2209, secondary-report_2210, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1232 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_307: PASS
**Evidence** cited 10 records (case_307, scope_480, outcome-report_2161, outcome-report_2163, secondary-report_1114, secondary-report_1115, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_42 in scope_480 $151; $9 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_308: PASS
**Evidence** cited 10 records (case_308, scope_482, outcome-report_2170, outcome-report_2171, secondary-report_1117, secondary-report_1118, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_131 in scope_482 $112; $8 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_309: PASS
**Evidence** cited 8 records (case_309, scope_484, outcome-report_2175, outcome-report_2177, secondary-report_1120, secondary-report_1121, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_38 in scope_484 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_311: PASS
**Evidence** cited 9 records (case_311, scope_486, outcome-report_2182, outcome-report_2183, secondary-report_1123, secondary-report_1124, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_132 in scope_486 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_312: PASS
**Evidence** cited 11 records (case_312, scope_838, scope_839, outcome-report_3369, outcome-report_3371, secondary-report_1671, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_838 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_313: PASS
**Evidence** cited 15 records (case_313, scope_1403, scope_1404, ad_81, outcome-report_5044, outcome-report_5046, ...); model-opened 16, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_1403 $95, ad_82 in scope_1404 $65; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_314: PASS
**Evidence** cited 8 records (case_314, scope_1235, outcome-report_4564, outcome-report_4566, secondary-report_2212, secondary-report_2213, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_1235 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_315: PASS
**Evidence** cited 9 records (case_315, scope_487, outcome-report_2187, outcome-report_2189, secondary-report_1125, secondary-report_1126, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_487 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_316: PASS
**Evidence** cited 13 records (case_316, scope_840, scope_841, scope_843, outcome-report_3373, outcome-report_3375, ...); model-opened 13, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_25 in scope_843 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_317: PASS
**Evidence** cited 15 records (case_317, scope_148, outcome-report_1166, outcome-report_1166, outcome-report_1168, outcome-report_1168, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_151 in scope_148 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_318: PASS
**Evidence** cited 15 records (case_318, scope_156, outcome-report_1190, outcome-report_1190, outcome-report_1192, outcome-report_1192, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_154 in scope_156 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_319: PASS
**Evidence** cited 15 records (case_319, scope_1405, scope_1406, ad_37, outcome-report_5050, outcome-report_5052, ...); model-opened 16, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_1405 $92, ad_38 in scope_1406 $63; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_320: PASS
**Evidence** cited 14 records (case_320, scope_1407, scope_1408, outcome-report_5056, outcome-report_5058, outcome-report_5060, ...); model-opened 14, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1407 $55, ad_118 in scope_1408 $85; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_322: PASS
**Evidence** cited 8 records (case_322, scope_488, outcome-report_2191, outcome-report_2193, secondary-report_1127, secondary-report_1128, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_488 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_323: PASS
**Evidence** cited 8 records (case_323, scope_490, outcome-report_2199, outcome-report_2200, secondary-report_1130, secondary-report_1131, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_05 in scope_490 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_325: PASS
**Evidence** cited 8 records (case_325, scope_1238, outcome-report_4573, outcome-report_4575, secondary-report_2215, secondary-report_2216, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_1238 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_326: WARN
**Evidence** cited 8 records (case_326, scope_1240, outcome-report_4582, outcome-report_4584, secondary-report_2218, secondary-report_2219, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_1240 $135; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_327: PASS
**Evidence** cited 9 records (case_327, scope_492, outcome-report_2205, outcome-report_2206, secondary-report_1133, secondary-report_1134, ...); model-opened 8, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_86 in scope_492 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_328: PASS
**Evidence** cited 14 records (case_328, scope_1409, scope_1410, outcome-report_5062, outcome-report_5064, outcome-report_5066, ...); model-opened 16, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1409 $90, ad_118 in scope_1410 $60; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_329: PASS
**Evidence** cited 9 records (case_329, scope_493, scope_494, outcome-report_2209, outcome-report_2211, secondary-report_1135, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_493 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_330: PASS
**Evidence** cited 14 records (case_330, scope_848, scope_849, outcome-report_3392, outcome-report_3394, outcome-report_3396, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_848 $67, ad_23 in scope_849 $35; $33 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_331: PASS
**Evidence** cited 9 records (case_331, scope_1243, ad_91, outcome-report_4588, outcome-report_4590, secondary-report_2221, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 2 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_1243 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_332: PASS
**Evidence** cited 12 records (case_332, scope_1411, scope_1412, ad_46, outcome-report_5068, outcome-report_5070, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_1411 $70, ad_47 in scope_1412 $35; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_333: PASS
**Evidence** cited 12 records (case_333, scope_1413, scope_1414, ad_72, outcome-report_5072, outcome-report_5074, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_1413 $85, ad_71 in scope_1414 $50; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_334: PASS
**Evidence** cited 14 records (case_334, scope_850, scope_851, outcome-report_3399, outcome-report_3401, outcome-report_3403, ...); model-opened 12, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_23 in scope_850 $67, ad_23 in scope_851 $35; $33 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_335: PASS
**Evidence** cited 11 records (case_335, scope_852, scope_853, outcome-report_3406, outcome-report_3408, secondary-report_1688, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_34 in scope_853 $75; $75 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_336: PASS
**Evidence** cited 8 records (case_336, scope_1246, outcome-report_4597, outcome-report_4599, secondary-report_2224, secondary-report_2225, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1246 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_337: PASS
**Evidence** cited 8 records (case_337, scope_144, outcome-report_1154, outcome-report_1156, secondary-report_639, secondary-report_640, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_149 in scope_144 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_339: PASS
**Evidence** cited 8 records (case_339, scope_498, outcome-report_2223, outcome-report_2225, secondary-report_1141, secondary-report_1142, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_498 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_340: PASS
**Evidence** cited 15 records (case_340, scope_854, scope_855, outcome-report_3410, outcome-report_3412, outcome-report_3414, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_854 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_342: PASS
**Evidence** cited 15 records (case_342, scope_859, scope_860, outcome-report_3429, outcome-report_3431, outcome-report_3433, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_101 in scope_860 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_343: PASS
**Evidence** cited 10 records (case_343, scope_500, outcome-report_2230, outcome-report_2232, secondary-report_1144, secondary-report_1145, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_82 in scope_500 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_346: PASS
**Evidence** cited 10 records (case_346, scope_504, outcome-report_2244, outcome-report_2246, secondary-report_1150, secondary-report_1151, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_93 in scope_504 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_347: PASS
**Evidence** cited 15 records (case_347, scope_158, outcome-report_1196, outcome-report_1196, outcome-report_1198, outcome-report_1198, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_155 in scope_158 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_348: PASS
**Evidence** cited 9 records (case_348, scope_506, outcome-report_2252, outcome-report_2254, secondary-report_1153, secondary-report_1154, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_506 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_349: PASS
**Evidence** cited 8 records (case_349, scope_507, outcome-report_2256, outcome-report_2258, secondary-report_2501, secondary-report_2502, ...); model-opened 10, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_25 in scope_507 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_350: PASS
**Evidence** cited 8 records (case_350, scope_1249, outcome-report_4606, outcome-report_4608, secondary-report_2227, secondary-report_2228, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_1249 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_351: PASS
**Evidence** cited 8 records (case_351, scope_865, outcome-report_3452, outcome-report_3454, secondary-report_1710, secondary-report_1711, ...); model-opened 10, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_38 in scope_865 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_352: PASS
**Evidence** cited 14 records (case_352, scope_299, scope_300, ad_29, outcome-report_1535, outcome-report_1537, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_299 $69, ad_29 in scope_300 $75; $71 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_353: PASS
**Evidence** cited 14 records (case_353, scope_867, scope_868, outcome-report_3460, outcome-report_3462, outcome-report_3464, ...); model-opened 12, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_867 $70, ad_108 in scope_868 $35; $35 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_354: PASS
**Evidence** cited 8 records (case_354, scope_1252, outcome-report_4614, outcome-report_4616, secondary-report_2230, secondary-report_2231, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_1252 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_355: PASS
**Evidence** cited 21 records (case_355, scope_248, outcome-report_1470, outcome-report_1470, outcome-report_1472, outcome-report_1472, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_187 in scope_248 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_358: PASS
**Evidence** cited 8 records (case_358, scope_509, outcome-report_2263, outcome-report_2265, secondary-report_2520, secondary-report_2521, ...); model-opened 9, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_140 in scope_509 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_359: PASS
**Evidence** cited 9 records (case_359, scope_1255, ad_122, outcome-report_4622, outcome-report_4624, secondary-report_2233, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 2 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1255 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_360: PASS
**Evidence** cited 8 records (case_360, scope_511, outcome-report_2270, outcome-report_2272, secondary-report_1161, secondary-report_1162, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_511 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_361: PASS
**Evidence** cited 8 records (case_361, scope_513, outcome-report_2276, outcome-report_2278, secondary-report_1164, secondary-report_1165, ...); model-opened 8, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 1 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_513 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_362: PASS
**Evidence** cited 8 records (case_362, scope_874, outcome-report_3483, outcome-report_3485, secondary-report_1725, secondary-report_1726, ...); model-opened 22, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_874 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_364: PASS
**Evidence** cited 8 records (case_364, scope_1258, outcome-report_4631, outcome-report_4633, secondary-report_2236, secondary-report_2237, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_1258 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_365: PASS
**Evidence** cited 11 records (case_365, scope_877, scope_878, outcome-report_3495, outcome-report_3497, secondary-report_1731, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_877 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_366: PASS
**Evidence** cited 9 records (case_366, scope_517, outcome-report_2290, outcome-report_2291, secondary-report_1170, secondary-report_1171, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_29 in scope_517 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_367: PASS
**Evidence** cited 11 records (case_367, scope_879, scope_880, outcome-report_3499, outcome-report_3501, secondary-report_1733, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_12 in scope_880 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_370: PASS
**Evidence** cited 11 records (case_370, scope_883, scope_884, outcome-report_3507, outcome-report_3509, secondary-report_1737, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_42 in scope_884 $80; $80 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_371: PASS
**Evidence** cited 9 records (case_371, scope_1261, ad_78, outcome-report_4640, outcome-report_4642, secondary-report_2239, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_1261 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_372: PASS
**Evidence** cited 8 records (case_372, scope_886, outcome-report_3515, outcome-report_3517, secondary-report_1741, secondary-report_1742, ...); model-opened 10, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_118 in scope_886 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_374: PASS
**Evidence** cited 14 records (case_374, scope_305, scope_306, ad_33, outcome-report_1553, outcome-report_1555, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_305 $88, ad_34 in scope_306 $82; $37 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_375: PASS
**Evidence** cited 12 records (case_375, scope_1415, scope_1416, ad_113, outcome-report_5076, outcome-report_5078, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_1415 $82, ad_114 in scope_1416 $48; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_376: WARN
**Evidence** cited 19 records (case_376, scope_1263, outcome-report_5242, outcome-report_5242, outcome-report_5243, outcome-report_5243, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_205 in scope_1263 $140; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_377: PASS
**Evidence** cited 9 records (case_377, scope_1266, ad_17, outcome-report_4655, outcome-report_4657, secondary-report_2245, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_1266 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_378: PASS
**Evidence** cited 8 records (case_378, scope_215, outcome-report_1370, outcome-report_1372, secondary-report_752, secondary-report_753, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_175 in scope_215 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_379: WARN
**Evidence** cited 19 records (case_379, scope_1268, outcome-report_5248, outcome-report_5248, outcome-report_5249, outcome-report_5249, ...); model-opened 16, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_207 in scope_1268 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_380: PASS
**Evidence** cited 8 records (case_380, scope_521, outcome-report_2305, outcome-report_2306, secondary-report_2513, secondary-report_2514, ...); model-opened 11, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_521 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_382: PASS
**Evidence** cited 8 records (case_382, scope_525, outcome-report_2319, outcome-report_2320, secondary-report_2522, secondary-report_2523, ...); model-opened 10, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_525 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_383: PASS
**Evidence** cited 12 records (case_383, scope_1417, scope_1418, ad_85, outcome-report_5080, outcome-report_5082, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_1417 $70, ad_86 in scope_1418 $50; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_384: PASS
**Evidence** cited 9 records (case_384, scope_1271, ad_95, outcome-report_4670, outcome-report_4672, secondary-report_2251, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 2 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_1271 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_385: PASS
**Evidence** cited 11 records (case_385, scope_890, scope_891, outcome-report_3530, outcome-report_3532, secondary-report_1748, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_98 in scope_891 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_386: PASS
**Evidence** cited 12 records (case_386, scope_1419, scope_1420, ad_107, outcome-report_5084, outcome-report_5086, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_1419 $80, ad_108 in scope_1420 $60; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_387: PASS
**Evidence** cited 8 records (case_387, scope_892, outcome-report_3534, outcome-report_3536, secondary-report_1750, secondary-report_1751, ...); model-opened 9, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_892 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_388: WARN
**Evidence** cited 17 records (case_388, scope_1273, outcome-report_5266, outcome-report_5266, outcome-report_5267, outcome-report_5267, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_216 in scope_1273 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_389: PASS
**Evidence** cited 8 records (case_389, scope_527, outcome-report_2326, outcome-report_2327, secondary-report_2509, secondary-report_2510, ...); model-opened 9, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_527 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_390: PASS
**Evidence** cited 9 records (case_390, scope_529, outcome-report_2332, outcome-report_2333, secondary-report_1188, secondary-report_1189, ...); model-opened 8, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_118 in scope_529 $75; $75 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_391: WARN
**Evidence** cited 19 records (case_391, scope_1275, outcome-report_5274, outcome-report_5274, outcome-report_5275, outcome-report_5275, ...); model-opened 19, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_221 in scope_1275 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_392: PASS
**Evidence** cited 12 records (case_392, scope_1421, scope_1422, ad_24, outcome-report_5088, outcome-report_5090, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_1421 $80, ad_25 in scope_1422 $45; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_393: PASS
**Evidence** cited 8 records (case_393, scope_129, outcome-report_1108, outcome-report_1110, secondary-report_615, secondary-report_616, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_144 in scope_129 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_394: WARN
**Evidence** cited 19 records (case_394, scope_896, outcome-report_5220, outcome-report_5220, outcome-report_5221, outcome-report_5221, ...); model-opened 20, code-opened 16 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_193 in scope_896 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_395: PASS
**Evidence** cited 8 records (case_395, scope_530, outcome-report_2336, outcome-report_2338, secondary-report_1190, secondary-report_1191, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_86 in scope_530 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_396: PASS
**Evidence** cited 14 records (case_396, scope_898, scope_899, outcome-report_3558, outcome-report_3560, outcome-report_3562, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_898 $60, ad_47 in scope_899 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_397: WARN
**Evidence** cited 19 records (case_397, scope_1277, outcome-report_5252, outcome-report_5252, outcome-report_5253, outcome-report_5253, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_209 in scope_1277 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_398: PASS
**Evidence** cited 11 records (case_398, scope_900, scope_901, outcome-report_3565, outcome-report_3567, secondary-report_1765, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_900 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_399: PASS
**Evidence** cited 15 records (case_399, scope_233, outcome-report_1424, outcome-report_1424, outcome-report_1426, outcome-report_1426, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_233 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_400: PASS
**Evidence** cited 11 records (case_400, scope_902, scope_903, outcome-report_3569, outcome-report_3571, secondary-report_1767, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_902 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_401: PASS
**Evidence** cited 12 records (case_401, scope_1423, scope_1424, ad_46, outcome-report_5092, outcome-report_5094, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_1423 $70, ad_47 in scope_1424 $50; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_402: PASS
**Evidence** cited 15 records (case_402, scope_1425, scope_1426, ad_68, outcome-report_5096, outcome-report_5098, ...); model-opened 16, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_1425 $52, ad_68 in scope_1426 $83; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_404: PASS
**Evidence** cited 15 records (case_404, scope_1427, scope_1428, ad_67, outcome-report_5102, outcome-report_5104, ...); model-opened 15, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_1427 $87, ad_68 in scope_1428 $58; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_406: PASS
**Evidence** cited 9 records (case_406, scope_534, outcome-report_2349, outcome-report_2350, secondary-report_1196, secondary-report_1197, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_114 in scope_534 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_407: WARN
**Evidence** cited 8 records (case_407, scope_1279, outcome-report_4697, outcome-report_4699, secondary-report_2263, secondary-report_2264, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_1279 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_408: PASS
**Evidence** cited 8 records (case_408, scope_536, outcome-report_2356, outcome-report_2358, secondary-report_1199, secondary-report_1200, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_114 in scope_536 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_409: WARN
**Evidence** cited 17 records (case_409, scope_1281, outcome-report_5260, outcome-report_5260, outcome-report_5261, outcome-report_5261, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_212 in scope_1281 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_411: PASS
**Evidence** cited 8 records (case_411, scope_202, outcome-report_1330, outcome-report_1332, secondary-report_731, secondary-report_732, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_171 in scope_202 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_412: PASS
**Evidence** cited 21 records (case_412, scope_135, outcome-report_1126, outcome-report_1126, outcome-report_1128, outcome-report_1128, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_146 in scope_135 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_413: PASS
**Evidence** cited 8 records (case_413, scope_1284, outcome-report_4709, outcome-report_4711, secondary-report_2269, secondary-report_2270, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_1284 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_414: PASS
**Evidence** cited 14 records (case_414, scope_321, scope_322, ad_92, outcome-report_1601, outcome-report_1603, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_321 $73, ad_93 in scope_322 $70; $41 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_415: PASS
**Evidence** cited 15 records (case_415, scope_185, outcome-report_1278, outcome-report_1278, outcome-report_1280, outcome-report_1280, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_166 in scope_185 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_416: PASS
**Evidence** cited 12 records (case_416, scope_1429, scope_1430, ad_107, outcome-report_5108, outcome-report_5110, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_1429 $80, ad_108 in scope_1430 $45; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_417: PASS
**Evidence** cited 8 records (case_417, scope_540, outcome-report_2368, outcome-report_2370, secondary-report_1205, secondary-report_1206, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_540 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_418: PASS
**Evidence** cited 10 records (case_418, scope_542, scope_543, outcome-report_2375, outcome-report_2377, secondary-report_1208, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_542 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_419: PASS
**Evidence** cited 14 records (case_419, scope_906, scope_907, outcome-report_3577, outcome-report_3579, outcome-report_3581, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_906 $60, ad_05 in scope_907 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_421: PASS
**Evidence** cited 9 records (case_421, scope_546, outcome-report_2386, outcome-report_2388, secondary-report_1213, secondary-report_1214, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_546 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_422: PASS
**Evidence** cited 9 records (case_422, scope_547, outcome-report_2391, outcome-report_2393, secondary-report_1215, secondary-report_1216, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_547 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_423: PASS
**Evidence** cited 11 records (case_423, scope_908, scope_909, outcome-report_3584, outcome-report_3586, secondary-report_1774, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_64 in scope_909 $70; $70 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_424: PASS
**Evidence** cited 8 records (case_424, scope_165, outcome-report_1218, outcome-report_1220, secondary-report_672, secondary-report_673, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_157 in scope_165 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_425: PASS
**Evidence** cited 8 records (case_425, scope_1287, outcome-report_4718, outcome-report_4720, secondary-report_2272, secondary-report_2273, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1287 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_426: WARN
**Evidence** cited 13 records (case_426, scope_297, scope_298, outcome-report_1529, outcome-report_1531, outcome-report_1533, ...); model-opened 15, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 0 findings kept, 0 finding dropped, step cap hit; optimality greedy certificate: ok.
**Decision** ad_21 in scope_297 $58, ad_23 in scope_298 $77; $46 unallocated; verifier: W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks,

### case_427: PASS
**Evidence** cited 8 records (case_427, scope_244, outcome-report_1458, outcome-report_1460, secondary-report_799, secondary-report_800, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_185 in scope_244 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_429: PASS
**Evidence** cited 8 records (case_429, scope_548, outcome-report_2395, outcome-report_2397, secondary-report_2524, secondary-report_2525, ...); model-opened 9, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $140 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s)

### case_430: PASS
**Evidence** cited 14 records (case_430, scope_913, scope_914, outcome-report_3600, outcome-report_3602, outcome-report_3604, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_913 $72, ad_68 in scope_914 $35; $38 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_431: PASS
**Evidence** cited 8 records (case_431, scope_550, outcome-report_2404, outcome-report_2405, secondary-report_2503, secondary-report_2504, ...); model-opened 11, code-opened 3 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_550 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_432: PASS
**Evidence** cited 9 records (case_432, scope_552, outcome-report_2410, outcome-report_2411, secondary-report_1223, secondary-report_1224, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_23 in scope_552 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_433: WARN
**Evidence** cited 7 records (case_433, scope_253, ad_24, outcome-report_1486, secondary-report_813, ad-limit_698, ...); model-opened 11, code-opened 8 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_253 $110; $30 unallocated; verifier: W-GAP: EX-8: signed slot inventory: no test cost, available-budget or deadline fields; checked: budget identity, eligibility and caps, re-derivation of 1 metric entries, optimality, 7 citations, 1 com

### case_434: PASS
**Evidence** cited 9 records (case_434, scope_916, scope_918, outcome-report_3609, outcome-report_3613, secondary-report_1786, ...); model-opened 10, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_64 in scope_918 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_435: WARN
**Evidence** cited 19 records (case_435, scope_1289, outcome-report_5276, outcome-report_5276, outcome-report_5277, outcome-report_5277, ...); model-opened 19, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_220 in scope_1289 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_436: PASS
**Evidence** cited 11 records (case_436, scope_919, scope_920, outcome-report_3615, outcome-report_3617, secondary-report_1789, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_920 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_437: PASS
**Evidence** cited 15 records (case_437, scope_237, outcome-report_1436, outcome-report_1436, outcome-report_1438, outcome-report_1438, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_127 in scope_237 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_438: PASS
**Evidence** cited 8 records (case_438, scope_179, outcome-report_1260, outcome-report_1262, secondary-report_694, secondary-report_695, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_163 in scope_179 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_440: PASS
**Evidence** cited 10 records (case_440, scope_556, outcome-report_2424, outcome-report_2426, secondary-report_1229, secondary-report_1230, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_29 in scope_556 $138; $7 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_441: PASS
**Evidence** cited 14 records (case_441, scope_921, scope_922, outcome-report_3619, outcome-report_3621, outcome-report_3623, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_47 in scope_921 $60, ad_47 in scope_922 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_442: PASS
**Evidence** cited 4 records (case_442, scope_293, scope_294, ad-limit_19); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_12 in scope_294 $58, ad_13 in scope_293 $42; $20 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 4 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_443: PASS
**Evidence** cited 11 records (case_443, scope_923, scope_924, outcome-report_3626, outcome-report_3628, secondary-report_1794, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_923 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_444: PASS
**Evidence** cited 14 records (case_444, scope_925, scope_926, outcome-report_3630, outcome-report_3632, outcome-report_3634, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_925 $60, ad_86 in scope_926 $35; $25 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_446: PASS
**Evidence** cited 14 records (case_446, scope_323, scope_324, ad_101, outcome-report_1607, outcome-report_1609, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_102 in scope_323 $51, ad_101 in scope_324 $71; $54 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_447: PASS
**Evidence** cited 8 records (case_447, scope_930, outcome-report_3648, outcome-report_3650, secondary-report_1804, secondary-report_1805, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_05 in scope_930 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_448: PASS
**Evidence** cited 8 records (case_448, scope_1292, outcome-report_4733, outcome-report_4735, secondary-report_2278, secondary-report_2279, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1292 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_449: PASS
**Evidence** cited 22 records (case_449, scope_206, ad_173, outcome-report_1342, outcome-report_1342, outcome-report_1344, ...); model-opened 17, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_173 in scope_206 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_450: PASS
**Evidence** cited 15 records (case_450, scope_932, scope_933, outcome-report_3656, outcome-report_3658, outcome-report_3660, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_128 in scope_933 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_451: WARN
**Evidence** cited 8 records (case_451, scope_1294, outcome-report_4741, outcome-report_4743, secondary-report_2281, secondary-report_2282, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_1294 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_452: WARN
**Evidence** cited 9 records (case_452, scope_1296, scope_1297, outcome-report_4747, outcome-report_4749, secondary-report_2284, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_1297 $150; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 

### case_453: PASS
**Evidence** cited 8 records (case_453, scope_558, outcome-report_2431, outcome-report_2433, secondary-report_1232, secondary-report_1233, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_98 in scope_558 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_454: WARN
**Evidence** cited 17 records (case_454, scope_1299, outcome-report_5264, outcome-report_5264, outcome-report_5265, outcome-report_5265, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 0 findings kept, 0 finding dropped, step cap hit; optimality greedy certificate: ok.
**Decision** ad_215 in scope_1299 $155; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; W-CAP: investigate loop reached its step cap; checked: budget identity, eligibility and caps, re-derivation of

### case_455: WARN
**Evidence** cited 17 records (case_455, scope_1301, outcome-report_5268, outcome-report_5268, outcome-report_5269, outcome-report_5269, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_217 in scope_1301 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_456: WARN
**Evidence** cited 19 records (case_456, scope_1303, outcome-report_5224, outcome-report_5224, outcome-report_5225, outcome-report_5225, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_195 in scope_1303 $160; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_457: PASS
**Evidence** cited 23 records (case_457, scope_189, outcome-report_1290, outcome-report_1290, outcome-report_1292, outcome-report_1292, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_167 in scope_189 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 23 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_458: PASS
**Evidence** cited 15 records (case_458, scope_169, outcome-report_1230, outcome-report_1230, outcome-report_1232, outcome-report_1232, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_159 in scope_169 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_459: PASS
**Evidence** cited 9 records (case_459, scope_1306, outcome-report_4771, outcome-report_4773, secondary-report_2296, secondary-report_2297, ...); model-opened 13, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_1306 $110; $30 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_460: PASS
**Evidence** cited 15 records (case_460, scope_935, scope_936, outcome-report_3668, outcome-report_3670, outcome-report_3672, ...); model-opened 17, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_935 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_461: PASS
**Evidence** cited 8 records (case_461, scope_560, outcome-report_2437, outcome-report_2439, secondary-report_1235, secondary-report_1236, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_560 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_462: PASS
**Evidence** cited 11 records (case_462, scope_938, scope_939, outcome-report_3680, outcome-report_3682, secondary-report_1820, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_939 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_463: PASS
**Evidence** cited 14 records (case_463, scope_940, scope_941, outcome-report_3684, outcome-report_3686, outcome-report_3688, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_940 $62, ad_93 in scope_941 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_464: PASS
**Evidence** cited 8 records (case_464, scope_943, outcome-report_3695, outcome-report_3697, secondary-report_1827, secondary-report_1828, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_943 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_465: PASS
**Evidence** cited 15 records (case_465, scope_1431, scope_1432, ad_38, outcome-report_5112, outcome-report_5114, ...); model-opened 16, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_1431 $57, ad_38 in scope_1432 $88; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_466: PASS
**Evidence** cited 8 records (case_466, scope_562, outcome-report_2443, outcome-report_2445, secondary-report_1238, secondary-report_1239, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_562 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_467: PASS
**Evidence** cited 11 records (case_467, scope_945, scope_946, outcome-report_3703, outcome-report_3705, secondary-report_1831, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_945 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_468: PASS
**Evidence** cited 11 records (case_468, scope_947, scope_948, outcome-report_3707, outcome-report_3709, secondary-report_1833, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_947 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_469: PASS
**Evidence** cited 8 records (case_469, scope_1309, outcome-report_4779, outcome-report_4781, secondary-report_2299, secondary-report_2300, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_1309 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_470: PASS
**Evidence** cited 10 records (case_470, scope_564, outcome-report_2451, outcome-report_2452, secondary-report_1241, secondary-report_1242, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** no spend; $135 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s)

### case_471: PASS
**Evidence** cited 15 records (case_471, scope_152, outcome-report_1178, outcome-report_1178, outcome-report_1180, outcome-report_1180, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_153 in scope_152 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_472: PASS
**Evidence** cited 14 records (case_472, scope_949, scope_950, outcome-report_3711, outcome-report_3713, outcome-report_3715, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_949 $62, ad_51 in scope_950 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_473: PASS
**Evidence** cited 11 records (case_473, scope_951, scope_952, outcome-report_3718, outcome-report_3720, secondary-report_1838, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_38 in scope_952 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_474: PASS
**Evidence** cited 15 records (case_474, scope_231, outcome-report_1418, outcome-report_1418, outcome-report_1420, outcome-report_1420, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_182 in scope_231 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_477: PASS
**Evidence** cited 10 records (case_477, scope_568, outcome-report_2462, outcome-report_2464, secondary-report_1247, secondary-report_1248, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_12 in scope_568 $116; $14 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_479: PASS
**Evidence** cited 15 records (case_479, scope_227, outcome-report_1406, outcome-report_1406, outcome-report_1408, outcome-report_1408, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_181 in scope_227 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_480: PASS
**Evidence** cited 11 records (case_480, scope_955, scope_956, outcome-report_3726, outcome-report_3728, secondary-report_1842, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_955 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_481: PASS
**Evidence** cited 8 records (case_481, scope_572, outcome-report_2475, outcome-report_2477, secondary-report_1253, secondary-report_1254, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_572 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_482: PASS
**Evidence** cited 10 records (case_482, scope_574, ad_102, outcome-report_2482, outcome-report_2484, secondary-report_1256, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_101 in scope_574 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_483: PASS
**Evidence** cited 8 records (case_483, scope_1312, outcome-report_4787, outcome-report_4789, secondary-report_2302, secondary-report_2303, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_1312 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_484: PASS
**Evidence** cited 9 records (case_484, scope_957, scope_959, outcome-report_3730, outcome-report_3734, secondary-report_1844, ...); model-opened 10, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_957 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_485: PASS
**Evidence** cited 8 records (case_485, scope_1315, outcome-report_4795, outcome-report_4797, secondary-report_2305, secondary-report_2306, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_46 in scope_1315 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_486: PASS
**Evidence** cited 8 records (case_486, scope_183, outcome-report_1272, outcome-report_1274, secondary-report_700, secondary-report_701, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_165 in scope_183 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_487: PASS
**Evidence** cited 9 records (case_487, scope_576, outcome-report_2490, outcome-report_2491, secondary-report_1259, secondary-report_1260, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_05 in scope_576 $60; $60 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_488: PASS
**Evidence** cited 11 records (case_488, scope_961, scope_962, outcome-report_3738, outcome-report_3740, secondary-report_1848, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_961 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_490: WARN
**Evidence** cited 14 records (case_490, scope_317, scope_318, ad_75, outcome-report_1589, outcome-report_1591, ...); model-opened 12, code-opened 5 of the opened records.
**Reasoning** parse resolved; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_317 $85, ad_76 in scope_318 $78; $41 unallocated; verifier: W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, cla

### case_491: PASS
**Evidence** cited 8 records (case_491, scope_964, outcome-report_3746, outcome-report_3748, secondary-report_1852, secondary-report_1853, ...); model-opened 9, code-opened 13 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_132 in scope_964 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_492: PASS
**Evidence** cited 11 records (case_492, scope_966, scope_967, outcome-report_3754, outcome-report_3756, secondary-report_1856, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_967 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_494: PASS
**Evidence** cited 9 records (case_494, scope_1318, ad_10, outcome-report_4803, outcome-report_4805, secondary-report_2308, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_1318 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_495: PASS
**Evidence** cited 12 records (case_495, scope_1433, scope_1434, ad_131, outcome-report_5118, outcome-report_5120, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1433 $70, ad_132 in scope_1434 $50; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_497: PASS
**Evidence** cited 8 records (case_497, scope_581, outcome-report_2506, outcome-report_2508, secondary-report_1267, secondary-report_1268, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_581 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_498: PASS
**Evidence** cited 9 records (case_498, scope_583, outcome-report_2513, outcome-report_2514, secondary-report_1270, secondary-report_1271, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_583 $72; $73 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_499: PASS
**Evidence** cited 11 records (case_499, scope_970, scope_971, outcome-report_3765, outcome-report_3767, secondary-report_1861, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_970 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_500: PASS
**Evidence** cited 12 records (case_500, scope_1435, scope_1436, ad_139, outcome-report_5122, outcome-report_5124, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_1435 $75, ad_140 in scope_1436 $55; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_501: PASS
**Evidence** cited 8 records (case_501, scope_181, outcome-report_1266, outcome-report_1268, secondary-report_697, secondary-report_698, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_164 in scope_181 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_502: PASS
**Evidence** cited 8 records (case_502, scope_1321, outcome-report_4812, outcome-report_4814, secondary-report_2311, secondary-report_2312, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_01 in scope_1321 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_503: PASS
**Evidence** cited 8 records (case_503, scope_246, outcome-report_1464, outcome-report_1466, secondary-report_802, secondary-report_803, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_186 in scope_246 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_505: PASS
**Evidence** cited 14 records (case_505, scope_975, scope_976, outcome-report_3781, outcome-report_3783, outcome-report_3785, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_975 $75, ad_118 in scope_976 $35; $40 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_507: PASS
**Evidence** cited 8 records (case_507, scope_586, outcome-report_2523, outcome-report_2525, secondary-report_1275, secondary-report_1276, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_586 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_510: PASS
**Evidence** cited 8 records (case_510, scope_590, outcome-report_2536, outcome-report_2538, secondary-report_1281, secondary-report_1282, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_132 in scope_590 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_512: PASS
**Evidence** cited 14 records (case_512, scope_980, scope_981, outcome-report_3800, outcome-report_3802, outcome-report_3804, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_980 $62, ad_11 in scope_981 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_513: WARN
**Evidence** cited 10 records (case_513, scope_1323, outcome-report_4821, outcome-report_4823, secondary-report_2314, secondary-report_2499, ...); model-opened 20, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $135 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimalit

### case_514: PASS
**Evidence** cited 11 records (case_514, scope_982, scope_983, outcome-report_3807, outcome-report_3809, secondary-report_1881, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_93 in scope_983 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_515: PASS
**Evidence** cited 12 records (case_515, scope_1437, scope_1438, ad_72, outcome-report_5126, outcome-report_5128, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_1437 $85, ad_71 in scope_1438 $65; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_516: WARN
**Evidence** cited 8 records (case_516, scope_1325, outcome-report_4827, outcome-report_4829, secondary-report_2317, secondary-report_2318, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_1325 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_517: PASS
**Evidence** cited 8 records (case_517, scope_1328, outcome-report_4833, outcome-report_4835, secondary-report_2320, secondary-report_2321, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_1328 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_518: PASS
**Evidence** cited 10 records (case_518, scope_594, outcome-report_2550, outcome-report_2551, secondary-report_1287, secondary-report_1288, ...); model-opened 13, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_127 in scope_594 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_519: PASS
**Evidence** cited 13 records (case_519, scope_984, scope_985, scope_986, outcome-report_3811, outcome-report_3813, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_24 in scope_984 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 13 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_520: PASS
**Evidence** cited 10 records (case_520, scope_596, outcome-report_2557, outcome-report_2558, secondary-report_1290, secondary-report_1291, ...); model-opened 12, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_13 in scope_596 $123; $7 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_521: PASS
**Evidence** cited 8 records (case_521, scope_598, outcome-report_2562, outcome-report_2564, secondary-report_1293, secondary-report_1294, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_598 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_522: PASS
**Evidence** cited 9 records (case_522, scope_600, outcome-report_2569, outcome-report_2570, secondary-report_1296, secondary-report_1297, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_93 in scope_600 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_523: PASS
**Evidence** cited 12 records (case_523, scope_1439, scope_1440, ad_85, outcome-report_5130, outcome-report_5132, ...); model-opened 9, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_1439 $70, ad_86 in scope_1440 $35; $15 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_525: PASS
**Evidence** cited 9 records (case_525, scope_601, outcome-report_2574, outcome-report_2575, secondary-report_1298, secondary-report_1299, ...); model-opened 8, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 5 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_108 in scope_601 $70; $70 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_526: PASS
**Evidence** cited 14 records (case_526, scope_990, scope_991, outcome-report_3826, outcome-report_3828, outcome-report_3830, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_990 $65, ad_98 in scope_991 $35; $30 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_528: PASS
**Evidence** cited 15 records (case_528, scope_211, outcome-report_1358, outcome-report_1358, outcome-report_1360, outcome-report_1360, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_174 in scope_211 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_529: PASS
**Evidence** cited 14 records (case_529, scope_994, scope_995, outcome-report_3837, outcome-report_3839, outcome-report_3841, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_93 in scope_994 $62, ad_93 in scope_995 $35; $28 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_531: PASS
**Evidence** cited 15 records (case_531, scope_219, outcome-report_1382, outcome-report_1382, outcome-report_1384, outcome-report_1384, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_177 in scope_219 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_532: PASS
**Evidence** cited 8 records (case_532, scope_1441, outcome-report_5134, outcome-report_5136, secondary-report_2460, secondary-report_2461, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_1441 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_533: PASS
**Evidence** cited 15 records (case_533, scope_1442, scope_1443, ad_42, outcome-report_5138, outcome-report_5140, ...); model-opened 16, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_1442 $60, ad_42 in scope_1443 $90; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_534: PASS
**Evidence** cited 8 records (case_534, scope_1331, outcome-report_4842, outcome-report_4844, secondary-report_2323, secondary-report_2324, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1331 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_535: PASS
**Evidence** cited 9 records (case_535, scope_605, outcome-report_2589, outcome-report_2591, secondary-report_1304, secondary-report_1305, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_605 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_536: WARN
**Evidence** cited 19 records (case_536, scope_1333, outcome-report_5244, outcome-report_5244, outcome-report_5245, outcome-report_5245, ...); model-opened 19, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_204 in scope_1333 $140; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_537: PASS
**Evidence** cited 14 records (case_537, scope_996, scope_997, outcome-report_3844, outcome-report_3846, outcome-report_3848, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_55 in scope_996 $65, ad_55 in scope_997 $35; $30 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_538: PASS
**Evidence** cited 15 records (case_538, scope_998, scope_999, outcome-report_3851, outcome-report_3853, outcome-report_3855, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_23 in scope_999 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_539: PASS
**Evidence** cited 8 records (case_539, scope_127, outcome-report_1102, outcome-report_1104, secondary-report_612, secondary-report_613, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_143 in scope_127 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_541: PASS
**Evidence** cited 18 records (case_541, scope_250, outcome-report_1478, outcome-report_1478, outcome-report_1480, outcome-report_1480, ...); model-opened 18, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_250 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 18 citations, 2 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_542: PASS
**Evidence** cited 8 records (case_542, scope_606, outcome-report_2593, outcome-report_2595, secondary-report_1306, secondary-report_1307, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_108 in scope_606 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_543: PASS
**Evidence** cited 8 records (case_543, scope_1003, outcome-report_3870, outcome-report_3872, secondary-report_1910, secondary-report_1911, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_1003 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_544: PASS
**Evidence** cited 11 records (case_544, scope_1006, scope_1007, outcome-report_3882, outcome-report_3884, secondary-report_1916, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1006 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_545: PASS
**Evidence** cited 9 records (case_545, scope_608, outcome-report_2600, outcome-report_2601, secondary-report_1309, secondary-report_1310, ...); model-opened 8, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_98 in scope_608 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_546: PASS
**Evidence** cited 14 records (case_546, scope_1008, scope_1009, outcome-report_3886, outcome-report_3888, outcome-report_3890, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_29 in scope_1008 $72, ad_29 in scope_1009 $35; $38 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_547: PASS
**Evidence** cited 15 records (case_547, scope_1010, scope_1011, outcome-report_3893, outcome-report_3895, outcome-report_3897, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_1011 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_548: PASS
**Evidence** cited 8 records (case_548, scope_609, outcome-report_2604, outcome-report_2606, secondary-report_1311, secondary-report_1312, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_609 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_550: PASS
**Evidence** cited 15 records (case_550, scope_131, outcome-report_1114, outcome-report_1114, outcome-report_1116, outcome-report_1116, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_145 in scope_131 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_551: PASS
**Evidence** cited 8 records (case_551, scope_613, outcome-report_2618, outcome-report_2620, secondary-report_1317, secondary-report_1318, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 1 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_136 in scope_613 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_552: PASS
**Evidence** cited 14 records (case_552, scope_1013, scope_1014, outcome-report_3905, outcome-report_3907, outcome-report_3909, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1013 $70, ad_64 in scope_1014 $35; $35 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_553: PASS
**Evidence** cited 8 records (case_553, scope_615, outcome-report_2624, outcome-report_2626, secondary-report_1320, secondary-report_1321, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_615 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_554: PASS
**Evidence** cited 8 records (case_554, scope_617, outcome-report_2632, outcome-report_2633, secondary-report_1323, secondary-report_1324, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_114 in scope_617 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_555: PASS
**Evidence** cited 9 records (case_555, scope_619, outcome-report_2638, outcome-report_2639, secondary-report_1326, secondary-report_1327, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_64 in scope_619 $70; $70 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_556: PASS
**Evidence** cited 14 records (case_556, scope_1015, scope_1016, outcome-report_3912, outcome-report_3914, outcome-report_3916, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_28 in scope_1015 $72, ad_29 in scope_1016 $35; $38 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_557: PASS
**Evidence** cited 11 records (case_557, scope_1017, scope_1018, outcome-report_3919, outcome-report_3921, secondary-report_1933, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_1018 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_559: PASS
**Evidence** cited 9 records (case_559, scope_622, outcome-report_2650, outcome-report_2651, secondary-report_1331, secondary-report_1332, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_622 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_561: PASS
**Evidence** cited 15 records (case_561, scope_187, outcome-report_1284, outcome-report_1284, outcome-report_1286, outcome-report_1286, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_187 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_562: PASS
**Evidence** cited 8 records (case_562, scope_623, outcome-report_2654, outcome-report_2656, secondary-report_1333, secondary-report_1334, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_54 in scope_623 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_565: PASS
**Evidence** cited 21 records (case_565, scope_239, outcome-report_1442, outcome-report_1442, outcome-report_1444, outcome-report_1444, ...); model-opened 17, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_184 in scope_239 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 21 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_567: PASS
**Evidence** cited 11 records (case_567, scope_1025, scope_1026, outcome-report_3938, outcome-report_3940, secondary-report_1942, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_1025 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_568: PASS
**Evidence** cited 9 records (case_568, scope_627, outcome-report_2667, outcome-report_2669, secondary-report_1339, secondary-report_1340, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_09 in scope_627 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_569: PASS
**Evidence** cited 8 records (case_569, scope_1444, outcome-report_5144, outcome-report_5146, secondary-report_2465, secondary-report_2466, ...); model-opened 8, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_1444 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_570: WARN
**Evidence** cited 11 records (case_570, scope_1335, ad_12, outcome-report_4857, outcome-report_4859, secondary-report_2329, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_12 in scope_1335 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0

### case_571: PASS
**Evidence** cited 10 records (case_571, scope_628, ad_21, outcome-report_2672, outcome-report_2674, secondary-report_1341, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_23 in scope_628 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_572: WARN
**Evidence** cited 8 records (case_572, scope_1337, outcome-report_4863, outcome-report_4865, secondary-report_2332, secondary-report_2333, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1337 $120; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_573: PASS
**Evidence** cited 8 records (case_573, scope_1340, outcome-report_4869, outcome-report_4871, secondary-report_2335, secondary-report_2336, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_113 in scope_1340 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_574: PASS
**Evidence** cited 11 records (case_574, scope_1027, scope_1028, outcome-report_3942, outcome-report_3944, secondary-report_1944, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_1027 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_575: PASS
**Evidence** cited 14 records (case_575, scope_1029, scope_1030, outcome-report_3946, outcome-report_3948, outcome-report_3950, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_34 in scope_1029 $75, ad_34 in scope_1030 $35; $40 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_576: PASS
**Evidence** cited 11 records (case_576, scope_1031, scope_1032, outcome-report_3953, outcome-report_3955, secondary-report_1949, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_61 in scope_1032 $67; $68 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_577: PASS
**Evidence** cited 8 records (case_577, scope_630, outcome-report_2679, outcome-report_2681, secondary-report_1344, secondary-report_1345, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_51 in scope_630 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_578: PASS
**Evidence** cited 10 records (case_578, scope_632, ad_107, outcome-report_2686, outcome-report_2688, secondary-report_1347, ...); model-opened 10, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_108 in scope_632 $70; $70 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_579: WARN
**Evidence** cited 17 records (case_579, scope_1342, outcome-report_5256, outcome-report_5256, outcome-report_5257, outcome-report_5257, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_210 in scope_1342 $140; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_580: PASS
**Evidence** cited 8 records (case_580, scope_634, outcome-report_2693, outcome-report_2695, secondary-report_1350, secondary-report_1351, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 1 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_82 in scope_634 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_581: WARN
**Evidence** cited 8 records (case_581, scope_1344, outcome-report_4883, outcome-report_4885, secondary-report_2341, secondary-report_2342, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $145 unallocated; verifier: W-FIT-UNSTABLE: placement fit not stable across 3 runs; nothing booked; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 c

### case_582: PASS
**Evidence** cited 9 records (case_582, scope_1347, scope_1348, outcome-report_4889, outcome-report_4891, secondary-report_2344, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_72 in scope_1347 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_584: PASS
**Evidence** cited 14 records (case_584, scope_1033, scope_1034, outcome-report_3957, outcome-report_3959, outcome-report_3961, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_42 in scope_1033 $80, ad_42 in scope_1034 $35; $45 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_585: PASS
**Evidence** cited 14 records (case_585, scope_1035, scope_1036, outcome-report_3964, outcome-report_3966, outcome-report_3968, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_118 in scope_1035 $75, ad_118 in scope_1036 $35; $40 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_586: PASS
**Evidence** cited 10 records (case_586, scope_638, outcome-report_2707, outcome-report_2708, secondary-report_1356, secondary-report_1357, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_75 in scope_638 $139; $16 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_587: PASS
**Evidence** cited 8 records (case_587, scope_1351, outcome-report_4897, outcome-report_4899, secondary-report_2347, secondary-report_2348, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_1351 $135; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_588: WARN
**Evidence** cited 17 records (case_588, scope_1353, outcome-report_5272, outcome-report_5272, outcome-report_5273, outcome-report_5273, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 6 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_218 in scope_1353 $125; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 17 citations, 2

### case_589: PASS
**Evidence** cited 11 records (case_589, scope_1037, scope_1038, outcome-report_3971, outcome-report_3973, secondary-report_1957, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_1037 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_590: PASS
**Evidence** cited 8 records (case_590, scope_640, outcome-report_2712, outcome-report_2714, secondary-report_1359, secondary-report_1360, ...); model-opened 9, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_640 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_591: PASS
**Evidence** cited 14 records (case_591, scope_1039, scope_1040, outcome-report_3975, outcome-report_3977, outcome-report_3979, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_124 in scope_1039 $77, ad_124 in scope_1040 $35; $43 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_592: WARN
**Evidence** cited 14 records (case_592, scope_315, scope_316, ad_76, outcome-report_1583, outcome-report_1585, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse resolved; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_75 in scope_315 $69, ad_76 in scope_316 $78; $57 unallocated; verifier: W-PARSE: parse dispute settled by policy; checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, cla

### case_593: PASS
**Evidence** cited 8 records (case_593, scope_1041, outcome-report_3982, outcome-report_3984, secondary-report_1962, secondary-report_1963, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_1041 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_595: WARN
**Evidence** cited 9 records (case_595, scope_1355, scope_1356, outcome-report_4912, outcome-report_4914, secondary-report_2353, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_1355 $150; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 

### case_596: PASS
**Evidence** cited 19 records (case_596, scope_162, ad_41, outcome-report_1210, outcome-report_1210, outcome-report_1212, ...); model-opened 18, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_162 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_597: PASS
**Evidence** cited 9 records (case_597, scope_642, outcome-report_2719, outcome-report_2720, secondary-report_1362, secondary-report_1363, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_11 in scope_642 $62; $63 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_598: PASS
**Evidence** cited 14 records (case_598, scope_303, scope_304, ad_34, outcome-report_1547, outcome-report_1549, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_33 in scope_303 $60, ad_34 in scope_304 $82; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_599: WARN
**Evidence** cited 8 records (case_599, scope_1358, outcome-report_4918, outcome-report_4920, secondary-report_2356, secondary-report_2357, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_58 in scope_1358 $135; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_600: PASS
**Evidence** cited 15 records (case_600, scope_1445, scope_1446, ad_64, outcome-report_5148, outcome-report_5150, ...); model-opened 16, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_63 in scope_1445 $50, ad_64 in scope_1446 $80; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_601: PASS
**Evidence** cited 9 records (case_601, scope_1361, ad_17, outcome-report_4924, outcome-report_4926, secondary-report_2359, ...); model-opened 11, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 1 finding dropped; optimality greedy certificate: ok.
**Decision** ad_13 in scope_1361 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_602: PASS
**Evidence** cited 8 records (case_602, scope_1047, outcome-report_4006, outcome-report_4008, secondary-report_1974, secondary-report_1975, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_131 in scope_1047 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_603: PASS
**Evidence** cited 8 records (case_603, scope_1050, outcome-report_4018, outcome-report_4020, secondary-report_1980, secondary-report_1981, ...); model-opened 21, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_67 in scope_1050 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_604: PASS
**Evidence** cited 9 records (case_604, scope_643, scope_644, outcome-report_2725, outcome-report_2726, secondary-report_1364, ...); model-opened 12, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_71 in scope_644 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_605: PASS
**Evidence** cited 14 records (case_605, scope_1053, scope_1054, outcome-report_4030, outcome-report_4032, outcome-report_4034, ...); model-opened 12, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_68 in scope_1053 $72, ad_68 in scope_1054 $35; $38 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_606: PASS
**Evidence** cited 8 records (case_606, scope_1364, outcome-report_4933, outcome-report_4935, secondary-report_2362, secondary-report_2363, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_50 in scope_1364 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_607: PASS
**Evidence** cited 8 records (case_607, scope_1367, outcome-report_4941, outcome-report_4943, secondary-report_2365, secondary-report_2366, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_1367 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_608: PASS
**Evidence** cited 15 records (case_608, scope_1055, scope_1056, outcome-report_4037, outcome-report_4039, outcome-report_4041, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_29 in scope_1056 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_609: PASS
**Evidence** cited 9 records (case_609, scope_646, outcome-report_2731, outcome-report_2732, secondary-report_1367, secondary-report_1368, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_140 in scope_646 $65; $65 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_610: WARN
**Evidence** cited 8 records (case_610, scope_1369, outcome-report_4950, outcome-report_4952, secondary-report_2368, secondary-report_2369, ...); model-opened 10, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_123 in scope_1369 $155; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 

### case_611: PASS
**Evidence** cited 15 records (case_611, scope_1058, scope_1059, outcome-report_4049, outcome-report_4051, outcome-report_4053, ...); model-opened 16, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_135 in scope_1058 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 4 metric entries, optimality, 15 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_612: WARN
**Evidence** cited 19 records (case_612, scope_1371, outcome-report_5228, outcome-report_5228, outcome-report_5229, outcome-report_5229, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 7 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_197 in scope_1371 $145; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_613: PASS
**Evidence** cited 8 records (case_613, scope_225, outcome-report_1400, outcome-report_1402, secondary-report_767, secondary-report_768, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_180 in scope_225 $145; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_614: WARN
**Evidence** cited 12 records (case_614, scope_1373, outcome-report_4962, outcome-report_4964, secondary-report_2374, secondary-report_2375, ...); model-opened 20, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_21 in scope_1373 $116; $19 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 12 citations, 0

### case_617: PASS
**Evidence** cited 11 records (case_617, scope_1066, scope_1067, outcome-report_4078, outcome-report_4080, secondary-report_2009, ...); model-opened 13, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_92 in scope_1066 $125; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_618: PASS
**Evidence** cited 15 records (case_618, scope_1447, scope_1448, ad_41, outcome-report_5154, outcome-report_5156, ...); model-opened 16, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_41 in scope_1447 $95, ad_42 in scope_1448 $65; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_619: PASS
**Evidence** cited 9 records (case_619, scope_647, outcome-report_2736, outcome-report_2737, secondary-report_1369, secondary-report_1370, ...); model-opened 9, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_82 in scope_647 $80; $80 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_620: PASS
**Evidence** cited 14 records (case_620, scope_1068, scope_1069, outcome-report_4082, outcome-report_4084, outcome-report_4086, ...); model-opened 13, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_64 in scope_1068 $70, ad_64 in scope_1069 $35; $35 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 14 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_621: PASS
**Evidence** cited 9 records (case_621, scope_648, outcome-report_2741, outcome-report_2743, secondary-report_1371, secondary-report_1372, ...); model-opened 10, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_85 in scope_648 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_622: PASS
**Evidence** cited 11 records (case_622, scope_1070, scope_1071, outcome-report_4089, outcome-report_4091, secondary-report_2014, ...); model-opened 12, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 6 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1070 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_624: PASS
**Evidence** cited 8 records (case_624, scope_1074, outcome-report_4097, outcome-report_4099, secondary-report_2018, secondary-report_2019, ...); model-opened 15, code-opened 7 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_117 in scope_1074 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_625: WARN
**Evidence** cited 10 records (case_625, scope_1375, outcome-report_4968, outcome-report_4970, secondary-report_2377, secondary-report_2378, ...); model-opened 16, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_1375 $128; $27 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 1 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0

### case_626: PASS
**Evidence** cited 10 records (case_626, scope_649, outcome-report_2747, outcome-report_2748, secondary-report_1373, secondary-report_1374, ...); model-opened 12, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality exhaustive enumeration: ok.
**Decision** ad_81 in scope_649 $160; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 10 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_627: WARN
**Evidence** cited 19 records (case_627, scope_1377, outcome-report_5240, outcome-report_5240, outcome-report_5241, outcome-report_5241, ...); model-opened 19, code-opened 10 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_203 in scope_1377 $130; $0 unallocated; verifier: W-FIT: model judged 2 candidate ad(s) against the requirement, 2 fit; 3 of 3 runs agreed; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 19 citations, 2

### case_628: PASS
**Evidence** cited 15 records (case_628, scope_1449, scope_1450, ad_82, outcome-report_5160, outcome-report_5162, ...); model-opened 11, code-opened 6 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_81 in scope_1449 $60, ad_82 in scope_1450 $90; $10 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_629: PASS
**Evidence** cited 11 records (case_629, scope_1077, scope_1078, outcome-report_4109, outcome-report_4111, secondary-report_2024, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_76 in scope_1078 $77; $78 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 11 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_631: PASS
**Evidence** cited 15 records (case_631, scope_1451, scope_1452, ad_97, outcome-report_5166, outcome-report_5168, ...); model-opened 13, code-opened 5 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_97 in scope_1451 $80, ad_98 in scope_1452 $50; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 3 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 2 allocation(s)

### case_632: PASS
**Evidence** cited 8 records (case_632, scope_194, outcome-report_1306, outcome-report_1308, secondary-report_718, secondary-report_719, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_168 in scope_194 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 8 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_634: PASS
**Evidence** cited 9 records (case_634, scope_653, outcome-report_2759, outcome-report_2761, secondary-report_1379, secondary-report_1380, ...); model-opened 10, code-opened 2 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_37 in scope_653 $155; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_635: PASS
**Evidence** cited 9 records (case_635, scope_654, outcome-report_2764, outcome-report_2766, secondary-report_1381, secondary-report_1382, ...); model-opened 11, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_139 in scope_654 $130; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 9 citations, 0 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_638: WARN
**Evidence** cited 22 records (case_638, scope_1453, ad_188, outcome-report_5172, outcome-report_5172, outcome-report_5174, ...); model-opened 14, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $150 unallocated; verifier: W-FIT-NOSPEND: model judged 2 candidate ad(s) against the requirement, 0 fit; 3 of 3 runs agreed; no spend; checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimalit

### case_639: PASS
**Evidence** cited 22 records (case_639, scope_1455, ad_188, outcome-report_5180, outcome-report_5180, outcome-report_5182, ...); model-opened 15, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 3 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_188 in scope_1455 $150; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 22 citations, 2 comparison(s), 1 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_640: PASS
**Evidence** cited 15 records (case_640, scope_1458, outcome-report_5188, outcome-report_5188, outcome-report_5190, outcome-report_5190, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 5 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_189 in scope_1458 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_641: PASS
**Evidence** cited 15 records (case_641, scope_1460, outcome-report_5194, outcome-report_5194, outcome-report_5196, outcome-report_5196, ...); model-opened 11, code-opened 4 of the opened records.
**Reasoning** parse agreed; investigation 7 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_190 in scope_1460 $120; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_642: PASS
**Evidence** cited 15 records (case_642, scope_1462, outcome-report_5200, outcome-report_5200, outcome-report_5202, outcome-report_5202, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 4 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** ad_107 in scope_1462 $140; $0 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 1 allocation(s)

### case_643: PASS
**Evidence** cited 15 records (case_643, scope_1464, outcome-report_5206, outcome-report_5206, outcome-report_5208, outcome-report_5208, ...); model-opened 14, code-opened 1 of the opened records.
**Reasoning** parse agreed; investigation 8 steps, 2 findings kept, 0 finding dropped; optimality greedy certificate: ok.
**Decision** no spend; $140 unallocated; verifier: checked: budget identity, eligibility and caps, re-derivation of 2 metric entries, optimality, 15 citations, 1 comparison(s), 0 creative entry(ies), asks, claims, placement fit; 0 allocation(s)

