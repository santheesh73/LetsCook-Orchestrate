# STATUS (final, 2026-12-13)

Phase: build, test-fix, self-audit, placement-fit, wording and documentation rounds done. Nothing submitted; the participant uploads.
Final `output.csv` sha256 `6afd0a1a1d3cf34db03669ec723a04a72febf8db5973512656f73fb082280967`. Verifier PASS 500 (see `code/evaluation/evaluation.md` for the PASS/WARN/FAIL breakdown). Worked plans 37/37 · 37/37 · 270/270. 218 tests pass; ruff clean.
Spend (all calls in `code/traces/llm_usage.jsonl`): $42.21 of $100 = gpt-6.1-sol $39.80 + gpt-6.2-sol $2.41. Final no-cache run: $17.01.
Known debt, not changed to protect the byte-identical output (also the EX-9 and EX-10 fixes, kept as `code/docs/patches/ex9_ex10_fix.patch`, see EX-12): seven functions in `code/letscook/` are over 40 lines (comparisons.analyzed 66, renderer.render 55, blocks.render 48, parse.model_facets 47, scanner.scan 44, agent._enrich 43, parse.decide 41) and two evaluator scripts exceed 60 lines. Open gaps: `code/docs/EXCEPTIONS.md` (EX-1 to EX-11).

(The sections below are the history of earlier rounds; where a figure differs from this header, this header is current.)

## Measured (MEASURED)
- preflight on output.csv: 0 FAIL, 1 UNKNOWN (no enums in contract). 500 rows, header exact.
- Two runs of `main.py`: identical, md5 11ee79dc707f3bb9c0fc1c97c224a1a6 (cached wording; cold-run noise floor UNKNOWN, would cost about $1).
- Worked plans 37/37, 37/37, 270/270. Verifier 500 PASS. ruff clean. check_log with contract: 0 FAIL.
- Ask coverage on all 500 rows (code/evaluation/ask_coverage_before.md): 34 of 675 asks flagged (5.0%), $9.38 total judge+wording spend so far. Hand-check of 10 flagged: 0 real misses, 10 false alarms (details in log.txt).
- code_shape: 1 FAIL (5 functions over 60 lines). coupling_scan: 38 literals equal dataset values, all spec enums (objective names).

## Self-score (practice estimate, not official: the weights are not published in problem_statement.md, README.md or SUBMISSION.md)
| Signal | Weight (practice, not official) | Pass/total (est.) | UNKNOWN | Weakest evidence |
|---|---|---|---|---|
| Code ZIP | 30 | about 17/28 | 3 | no model-driven tool loop; 5 long functions (code_shape); _solve was 214 lines before Fix 3; no function is over 40 lines now (code_shape 0 FAIL) |
| Output CSV | 30 | about 5/7 | 1 | 111 proposed tests have generic arms; sample accuracy 37/37 but wording differs from worked plans (pairwise 2 win, 33 loss, 2 tie) |
| Chat transcript | 10 | about 4/5 | 0 | tool= value mixed (Claude Code vs Claude Code (cloud session)); timestamps approximate |
| Interview | 30 | 0/5 | 5 | no CONSTANTS.md, no mock run, no interview-notes |

Weakest: Interview (practice weight 30, not started). Practice estimate, not official: about 47-55 of 100 before interview prep.

## 3 fixes, in order (not started)
1. Interview prep (+largest): CONSTANTS.md with provenance, one real row walkthrough (case_470), two limitations, mock run. About 1 h, gate: interview_drill.py 0 missing.
2. Generic test arms (111 rows): name the funded ad's actual varied element from its creative (headline, CTA, image) in code from ads data. No allocation change. About 1.5 h, gate: verifier + ask coverage + 37/37 intact.
3. Code shape: split the 5 functions over 60 lines (agent.py _solve first) with no behaviour change. About 1 h, gate: byte-identical output.csv md5.

## Fix log
- Fix 1 done (docs/INTERVIEW_PREP.md). Fix 2 done (ad-grounded test element, 53 rows). Fix 3 done (no function over 60 lines; code_shape 0 FAIL; output byte-identical to fix 2).
- Practice estimates only; not official.

## Placement-fit fix (2026-12-13, user-approved after the self-audit P0)
- New output.csv sha256 `6afd0a1a1d3cf34db03669ec723a04a72febf8db5973512656f73fb082280967` (was `29d29b551051af671031f4f67c4bcf0e9c6f69a546a3a818c8226d998e954a39`), two full runs identical.
- Changed allocation or unallocated (32 rows, all placement rows): 50, 61, 71, 75, 93, 101, 103, 132, 171, 188, 192, 236, 241, 242, 246, 267, 303, 391, 397, 409, 451, 452, 455, 513, 536, 572, 588, 599, 610, 614, 625, 638. Decision metrics identical on all 500.
- Expected list: all match except case_75 (no spend; EX-5) and case_452 (ad_72 in scope_1297, evidence in D-21). The must-stay rows are unchanged.
- Gate: samples 37/37 · 37/37 · 270/270; verifier 500 PASS; metamorphic and shuffle 0 violations; pytest 209 passed; ruff clean.

## Senior evaluation fixes (2026-12-13)
- output.csv sha256 `6afd0a1a1d3cf34db03669ec723a04a72febf8db5973512656f73fb082280967`; one varied element 9/9 on the worked plans; allocations, metrics, comparisons, creatives and citations unchanged on 500 rows; rationale changed on 6 no-spend placement rows (D-22). Verifier 500 PASS, pytest 212 passed, ruff clean, double run identical.

## Concrete wording and judge fixes (2026-12-13)
- output.csv sha256 `6afd0a1a1d3cf34db03669ec723a04a72febf8db5973512656f73fb082280967`; creative recommendations changed on 9 rows only (D-23); judge on 500 rows: 484 clean, remaining flags all false alarms; verifier 500 PASS; double run identical.
