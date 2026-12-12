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
| D-8 | Tie-break between equal-cost cells | objective, limit headroom, more confirmed outcomes, ad ID, scope ID | none | kickoff section 3.5; risk: case_570 ties and ad_12 wins by ad ID while the signed placement note is the real reason (label, REQ-D24) |
| D-9 | "at most one" is not a block unless block words appear | as built | none | `tests/test_golden.py::test_at_most_one_does_not_make_a_block` |
| D-10 | Holdout | 5 labelled rows (`holdout: 1` in `labels.json`: case_70, case_207, case_189, case_68, case_90); never tuned on; scored once in R4 | none | PROMPT 1 R1/R4 |
| D-11 | Cost guard | project cost per case before each call; default `COST_GUARD_USD=60`; lower the loop cap if the first 20 cases run expensive | `COST_GUARD_USD`, `INVESTIGATE_MAX_STEPS` | RECONSTRUCTION.md section 7 (owner has not yet chosen; proceeding autonomously on the stated default) |
| D-12 | Independent review input | Session R (a separate Claude Code session) runs `MODE: ANALYZE`, `RULES`, `DIFF`, `AUDIT`, `ATTACK`; its reports have not been pasted yet. Merge each: confirm or reject every point with file:line, log rule readings here. Session B never reviews its own work | n/a | PROMPT 1 |
| D-13 | Extra tests instead of a second model | the reviewer is also Claude and can share blind spots, so S2, S4, S5 and S6 each add at least one test built from an invented case, not from sample rows (REQ-X1 to REQ-X4) | n/a | PROMPT 1 standing rule 8 |

Open owner questions from R0 (cost cap, model-first allocation changes, Session R analyze report) were not answered before "go ahead with R1 and continue it autonomously"; D-5 and D-11 record the defaults taken. D-2's rule "accept model-over-scanner changes only when the resolve call quotes a span, and list every such diff for review" is the conservative reading and is kept.
