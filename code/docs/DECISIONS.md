# Decisions log (R1)

Rules with two readings are switchable by one config value; the default is the reading that reproduces the 37 worked plans and the labels.

| ID | Decision | Default | Switch | Evidence |
|---|---|---|---|---|
| D-1 | "Require at least N confirmed outcomes before funding an unproven option": reading A applies N to every candidate; reading B only to unproven ones | A (applies to all) | `MIN_OUTCOMES_SCOPE=all\|unproven` (added in S6) | labels case_43, case_70: all passing cells exceed N, so both readings give the same allocation; the 40 scored rows are identical under both until a case binds |
| D-2 | Model vs ADAPT/scanner disagreement on a field | `model_resolve` (one resolve call that must quote the span; unresolved = fail closed) | `PARSE_CONFLICT_POLICY=model_resolve\|template_wins` (added in S4) | one R4 experiment allowed; change record required before running it |
| D-3 | Cells with no scope cap and no ad-limit row | bounded by the budget only; trace reason "no cap recorded; bounded by budget" | none (owner decision) | owner, Fix Round 1: 58 cells in 44 cases, 30 passing, none with an `ad_limits` row; their questions treat the budget as the bound ("Which creative earns the next $145") |
| D-4 | case_59 ad_102 reservation | +$26.00 (floor(135 x 220 / 1024.2) = 28; 28 x (6.30 - 0.55) - 135) | none | owner correction; the kickoff's +31.75 was wrong; decision unchanged (fund ad_101 at +$46.65); label case_59 |
| D-5 | Docs location | new field-level docs in `code/docs/`; `docs/CONTRACT.md` stays because `check_log.py --contract docs/CONTRACT.md` and `docs/INTERVIEW_PREP.md` are referenced by earlier log entries | none | R1 prompt names `code/docs/`; moving the skill contract would break the log gate |
| D-6 | Bank copies of generated output | kept untracked in `banked/<tag>/` (git-ignored); the tag marks the code commit | none | AGENTS.md: "Keep the log, staged traces, and generated submission files out of version control" (wins over the prompt's "commit the current output") |
| D-7 | Git tags | created locally; the remote rejects tag pushes (`unexpected disconnect`), so only branch commits are pushed | none | `git push origin bank-v0` failed in R0; the tagged commit `2ae09fd` is on the pushed branch |
| D-8 | Tie-break between equal-cost cells | objective, limit headroom, more confirmed outcomes, ad ID, scope ID | none | kickoff section 3.5; applies only after the placement-fit filter (D-21) |
| D-9 | "at most one" is not a block unless block words appear | as built | none | `tests/test_golden.py::test_at_most_one_does_not_make_a_block` |
| D-10 | Holdout | 5 labelled rows (`holdout: 1` in `labels.json`: case_70, case_207, case_189, case_68, case_90); never tuned on; scored once in R4 | none | PROMPT 1 R1/R4 |
| D-11 | Cost guard | project cost per case before each call; default `COST_GUARD_USD=60`; lower the loop cap if the first 20 cases run expensive | `COST_GUARD_USD`, `INVESTIGATE_MAX_STEPS` | RECONSTRUCTION.md section 7 (owner has not yet chosen; proceeding autonomously on the stated default) |
| D-12 | Independent review input | Session R (a separate Claude Code session) runs `MODE: ANALYZE`, `RULES`, `DIFF`, `AUDIT`, `ATTACK`; its reports have not been pasted yet. Merge each: confirm or reject every point with file:line, log rule readings here. Session B never reviews its own work | n/a | PROMPT 1 |
| D-13 | Extra tests instead of a second model | the reviewer is also Claude and can share blind spots, so S2, S4, S5 and S6 each add at least one test built from an invented case, not from sample rows (REQ-X1 to REQ-X4) | n/a | PROMPT 1 standing rule 8 |

Open owner questions from R0 (cost cap, model-first allocation changes, Session R analyze report) were not answered before "go ahead with R1 and continue it autonomously"; D-5 and D-11 record the defaults taken. D-2's rule "accept model-over-scanner changes only when the resolve call quotes a span, and list every such diff for review" is the conservative reading and is kept.

## D-14 R4 noise floor (measured)
A cold rerun of the 37 worked plans (fresh cache, all stages live) changed 0 rows in allocations, unallocated, metrics and refs, and only wording (rationale 34, creative reasons 2, comparison findings 1). Per-column accuracy was identical. Keep rule for any change: gain of at least max(3 rows, noise + 2) on a numeric column with no correct row broken; for text columns noise is 0 rows, so any number-column change is signal. Detail: code/evaluation/noise.md.

## D-15 PARSE_CONFLICT_POLICY experiment: not run (change record)
- Metric it should move: allocation rows that differ between `model_resolve` and `template_wins`.
- Rows it could change: only the 3 of 500 where model and scanner disagreed (case_490, case_532, case_592), and all 3 already resolved to the scanner's reading.
- Rows it could fix: 0 (the resolve call already sides with the scanner on all 3); rows it could break: up to 3.
- Keep rule: gain of at least max(3 rows, noise + 2) = 3 rows with no correct row broken. The maximum possible gain is 0, so the rule cannot be met.
- Decision: not run; paid cost avoided. `PARSE_CONFLICT_POLICY` stays `model_resolve` (default).

## D-16 R4 holdout, scored once
The 5 holdout rows (case_70, case_207, case_189, case_68, case_90) were scored once, on allocations and unallocated amount only: 5 of 5 match their hand-derived labels. Facts about peers, tests and creative detail are not machine-scored; the case_68 peer-comparability gap is a known text gap (labels.json), not an allocation error. They were not used to tune anything.

## D-17 Isolated attribution is verified from the catalog
- Problem (MODE: ATTACK, run in Session B): 47 of the comparisons were credited to one element from the data's `changed_element` text. In 12 the arms' ads differ in two fields (copy+CTA 4, CTA+media 4, CTA+playback window 4); the note itself says "also reports a CTA difference" in 8 of them.
- Rule: the differing set D is read from `ads.sqlite` (copy, CTA, media file) plus, for the same media file, the arms' playback windows from `video_segment_metrics` (reported by the cutoff). `isolated attribution` needs randomized, settled, the note's one-change reading and |D| = 1. |D| >= 2 caps the level at `supported comparison`, sets `varied` to the real fields and says so in the finding. An unreadable ad or |D| = 0 also caps the level.
- Effect (measured, run): 12 of 500 rows change, in `comparisons_json` and `rationale` only; allocations, unallocated amounts and metrics are identical to bank-v0. 35 comparisons stay isolated; the 8 playback-window-only ones are verified by the window and stay isolated.
- Cost note: the finding text changed, so the wording cache missed on those 12 rows and the $30 cap blocked the rewrite; they carry the code-rendered text and are flagged `BudgetExceeded` in `flags.csv`. Refreshing them needs about 12 small calls.

## D-18 Brief, negation and ambiguous contribution (attack-review findings 2 to 4)
- Brief: `Tools.brief(campaign_id)` reads `dataset/campaign_briefs`. Measured (run): in all 500 requests the budget is at or below the brief's total (30 of 30 briefs) and at or below its testing allowance, so the two new guards (budget above total fails closed; test money capped by the allowance) change 0 rows. `get_case` returns the brief only with `LETSCOOK_BRIEF=1`: it changes every investigate prompt, so like `LETSCOOK_DELIMIT` it ships with a refreshed cache (EX-7).
- Negation: scanner families skip a match whose own sentence withdraws it (`do not want/need/require/treat/book...`, `without requiring`). `does not allow partial placement` is not withdrawn. Measured: 0 of 537 questions contain a negated mention, so 0 rows change; the verifier's ask scan carries its own copy of the guard.
- Contribution: a limit reason with two different `Contribution is $X per qualifying` values is ambiguous. No value is guessed; the row is a hard unresolved clause (nothing allocated). Measured: 0 of the dataset's limit reasons contain two different values, so 0 rows change.
- Reading B considered and rejected: take the last (or the largest) contribution value. Both can be planted, so neither is safe.


## D-19 The shipped output.csv is the cache replay, produced with `PARSE_CONFLICT_POLICY=template_wins` (final run)
- Problem: a fresh no-cache run (04:20 to 05:20 UTC, 4,949 paid calls, $17.01) read one two-option menu as a single quoted block and the resolve call sided with the model, so that row funded one ad and left $58 unallocated (verifier 499 PASS, 1 FAIL; EX-10). The user chose to settle disputed parse fields in favour of the independent reading, as a config switch with no code edit.
- Reading A (kept): run the one documented command with `PARSE_CONFLICT_POLICY=template_wins`. Measured (run): the only rows where model and scanner disagree are 3 of 500 (case_293, case_490, case_592); with the switch all 3 take the scanner's reading, which is the reading the verifier and the hand-derived labels confirm; allocations, unallocated amounts and metrics are identical to bank-v3 on all 500 rows.
- Reading B (rejected for the default): change the default in `parse.policy()` or make the booking quote check stricter (EX-10). Both are decision-logic edits after the freeze.
- Reproduction: the command below regenerates the same bytes from the shipped replay cache with zero paid calls (two replays in a row gave sha256 `29d29b55...`, see the log). A cold `--no-cache` run is not byte-reproducible: the models reject temperature 0.
- Cache side effect (measured, run): two cases with an identical code draft (case_132 and case_516; case_138 and case_426) ask the same prompt twice in a `--no-cache` run; the second live answer overwrites the first in the cache, so a replay gives both rows the later wording. Only wording moved (2 rows); allocations, unallocated amounts and metrics did not.

## D-20 A completed A/B test is cited in `evidence_refs_json` (final hand check)
- Problem (hand check, T4): all 72 rows that analyze a completed test named an ab-test id in `comparisons_json` and opened it in the ledger, but did not cite it in `evidence_refs_json`; the worked plans cite it (2 of 2). The problem statement says evidence refs list "the reports, comparisons, or creatives used".
- Change (user-approved after the freeze): `comparisons.analyzed()` adds one ref per analyzed test (`source_id` = the ab-test id, detail = arms and report date). Test: `tests/test_families.py::test_analyzed_comparison_id_is_cited_in_evidence_refs`.
- Effect (measured, run): `evidence_refs_json` changed on exactly 72 rows and only by adding an ab-test id; allocations, unallocated amounts and decision metrics are identical to the output before the change on all 500 rows; the verifier gives 500 PASS. Because the claim ledger of those 72 rows changed, the cached wording for them was re-read: creative reasons changed on 8 rows, comparison findings on 6 and rationales on 14, all wording only and all passing the number, id and status checks.

## D-21 Placement requirement is a fit filter before the planner (P0 from the final self-audit)
- Problem: 27 of 31 rows with a placement requirement were exact cost ties decided by ad ID, so the requirement never decided the funded ad (at least 9 rows funded the wrong creative).
- Change (user-approved): `letscook/fit.py`. One model call per triggered case (stage `fit`, prompt `fit-v1`) turns the question and the in-force notes into facets (CTA, media kind, place, copy, visual) and judges each candidate with a quote. Code verifies the facet text is in its source, decides CTA, media kind (none/still/gallery/video from the file type), place and absent terms itself, and accepts a copy or visual match only when the quote is an exact piece of the ad copy or the digest. Facets bind every candidate. None fits: no spend, with the reason. Unverifiable or failed call: fail closed with a flag. A $0 limit's reason is not a source (the gate already blocks it).
- Independent check: `evaluation/placement_fit.py` recomputes every recorded facet check from the records and `checks.py` excludes fit-blocked cells from the optimality check.
- Effect (measured, run): allocation or unallocated changed on 32 rows, all among the 74 triggered; decision metrics identical on all 500; samples 37/37 · 37/37 · 270/270; verifier 500 PASS; metamorphic 0 violations. New output.csv sha256 `9b6e47ccb5cdf86d820431524e8fbdae9d7b3a9bd6c457c0e2e2da297e9ae0e4` (was `29d29b551051af671031f4f67c4bcf0e9c6f69a546a3a818c8226d998e954a39`).
- Disagreements with the expected list, with evidence: case_452 books ad_72 in scope_1297 (copy names Parbhani, digest shows the red storefront and a Parbhani address, CPO $5.09, limit passed), not "no spend"; case_75 books nothing (EX-5).
- Constants: `DIGEST_CHARS` 6000 and `MAX_OUT` 2500 (chosen, labelled in fit.py).

## D-22 Accuracy fixes after the senior evaluation (wording and field shape only)
- Problem (measured on the 37 worked plans): the changed-element note "changed in both A and B" was reported as one varied entry (one varied element 8/9); a no-spend placement row said "No ad passed the eligibility ... checks" although an ad passed them and was kept out by the placement fit (case_513).
- Change: `comparisons._varied` lists "changed in both A and B" as two elements and the finding says the result cannot be credited to one element; the no-pass sentence names the placement requirement when fit kept a passing ad out. Tests: `tests/test_families.py` (two tests, invented text) and `tests/test_placement_fit.py::test_case_513_...`.
- Effect (measured, run): one varied element 9/9; allocations, unallocated amounts, metrics, creatives, comparisons and citations identical on all 500 rows; only the rationale of 6 no-spend placement rows changed. New output.csv sha256 `114b179e65f64ad89a6caf97d41ff9d3fa27fcb64f19d6883a41a77662f8397f` (was `9b6e47ccb5cdf86d820431524e8fbdae9d7b3a9bd6c457c0e2e2da297e9ae0e4`); two full runs identical.
- Not changed, on purpose: the exact creative element label (2/7) is the worked plans' free-text wording ("cup count", "delivery copy"), which cannot be reproduced without fitting; the extra "testable sentence" and "peer-inspired idea" creative entries (creative count 35/37) are the ask-coverage design the owner asked for.

## D-23 A concrete replacement line for the line a test would change (judge finding on case_570)
- Problem (AI judge on all 500 rows, read by hand): 9 creative recommendations said only "Test one rewritten version of this line"; case_570 explicitly asks to "suggest one wording change".
- Change: `wording.propose_line` asks the model for one replacement line using only the ad's own words; code rejects it unless it adds no number, claim word, causal word or capitalised name that the ad copy lacks, is not identical to the original and is at most 1.6 times its length (`LINE_MAX`, chosen). Any failure keeps the old placeholder. The judge also reads "recommend a test only if the settled count is zero" as a conditional ask, and its ledger now lists the amounts the request states and marks a final count of 0. Tests: `tests/test_line_proposal.py` (invented ads).
- Effect (measured, run): creative_recommendations_json changed on exactly 9 rows (all 9 now carry a concrete line, read by hand: no new fact); allocations, unallocated, metrics, comparisons, citations and rationale identical on all 500 rows; verifier 500 PASS; double run identical. New output.csv sha256 `6afd0a1a1d3cf34db03669ec723a04a72febf8db5973512656f73fb082280967` (was `114b179e65f64ad89a6caf97d41ff9d3fa27fcb64f19d6883a41a77662f8397f`). Judge on all 500: 484 clean (was 472); every remaining flag read by hand is a false alarm.


## D-24 Decision authority (final documentation round)
The full table (stage, who decides, what code verifies, can it move money, rows affected) is in `code/docs/INTERVIEW.md`, section "Decision authority". Summary: money is moved by PARSE (through the contract), FIT (a model judgement, code-verified quotes, 32 allocations), and code (EVIDENCE, GATES, PLAN). INVESTIGATE and WRITE cannot move money.
Spend reconciliation (all calls in `traces/llm_usage.jsonl`): $42.21 = gpt-6.1-sol $39.80 + gpt-6.2-sol $2.41.
