# Interview notes (R1)

## Pitch (one paragraph)

Let's Cook recommends where each client's next dollar should go. A request is parsed into a typed contract, evidence is loaded
through tools that enforce the cutoff and pick the true report (signed over plain, latest in tier, dashboard exports ignored),
and the model investigates the ambiguous parts: which completed comparison is meant, whether two arms can be pooled, whether a
peer ad is a fair benchmark, which frame or line of copy to cite. Every number comes from code. Code computes the metrics, applies
the gates, and fills the budget with one of five planner modes (greedy, net value, volume, quoted block, menu), then proves the
allocation is optimal. The model writes the explanation only from a ledger of verified facts, and code rejects any number or ID not in
that ledger. An independent verifier, which shares no code with the agent, re-derives every row from the raw data.

## One real row, input to output: case_82

- **Input:** cost per outcome, secondary "first exercise test failure rate" <= 12%, budget $125, `as_of` 2026-10-06. The question says
  "The shared cap covers ad_135 and ad_136 together", published and effective 2026-09-29 at $133 and 2026-10-05 at $110.
- **Parse:** shared cap -> the later effective value $110 supersedes $133 (both are on or before `as_of`).
- **Evidence:** scope_1381 (Northeast): ad_135 80 confirmed outcomes on $407.45 spend = $5.09, secondary 60/660 = 9.09% (pass);
  limit `ad-limit_490` = $72 (signed clearance). scope_1382 (West Coast): ad_136 50 outcomes = $8.15, 36/344 = 10.47% (pass);
  `ad-limit_491` = $53.
- **Decide:** greedy by cost: ad_135 gets $72; ad_136 would take $53 but only $110 - $72 = $38 remains under the shared cap.
  Allocations $72 + $38 = $110; $15 stays unallocated. Optimality holds: no unfunded passing cell has room.
- **Write:** "Fund ad_135 in Northeast ($72) and ad_136 in West Coast ($38) ... Leave $15 unallocated; all passing placements are at their caps ... The shared cap of $110 ...".
  The proposed test varies only the opening shot of ad_135; no price was given, so no cost fields.
- **Why it matters:** before Fix Round 1 the shared cap was ignored and the row funded $125, $15 over what the signed cap allows.
- **Check:** the verifier re-derives both cells from raw reports and checks the shared cap and the budget identity.

## Honest limits (as of bank-v0)

- At bank-v0 the model does not parse, choose evidence or read media at run time; that is what the reconstruction changes.
- The AI judge calibrates on easy controls and crude mutants, so its trust is optimistic.
- Known wrong or thin outputs found while labelling: slot-inventory test cost and deadline (case_433), peer window mismatch
  (case_68), brief without a borrowed detail (case_275), placement note behind a tie (case_570).

## Final run: where the model is called, what it decides, what code checks (measured on the final no-cache run of 500 requests)
| Stage | Model decides | Code checks | Calls / cost (final run) |
|---|---|---|---|
| PARSE | reads each request into a contract (booking style, minimums, shared caps, per-ad values, test price, contribution terms) | scanner and ADAPT re-parse independently; disagreement goes to one resolve call that must quote the source (or, with `template_wins`, to the scanner); unresolved fails closed | 504 calls, $1.55 |
| INVESTIGATE | which records to open (up to 8 steps) and which claims, pooling and peer verdicts to report | findings must cite ledger ids or are dropped (14 dropped); pooling needs a quote from the assignment note; peer verdicts are checked against goal, audience, placement, window | 3,880 calls, $14.35 |
| DECIDE | nothing | gates, planner, optimality certificate (500/500 pass) | none |
| WRITE | wording of rationale, creative reasons and comparison findings | numbers, quotes, statuses and record ids must come from the draft or the ledgers; one retry, then flag | 574 calls, $1.12 |
Total (usage_report.md): 4,958 logged calls, 5.81M tokens (11,619 per request), $17.01 ($0.034 per request), wall time 3,549 s (59.1 min) with 6 workers. Project spend to date about $47.31 of the $100 credit.
Measured (hybrid_proof.md): every case has a parse call and an investigate call; parse_status agreed 495, resolved 3 (case_293, case_490, case_592), model_only 2; agreement 99.0%. Steps per case: 4 to 8 (407 used 8); 5 hit the cap and are flagged (case_237, case_246, case_268, case_426, case_454). 704 of 5,578 cited records (12.6%) were opened only by code (the completeness guard), so the model is doing most of the investigating. Cited ids outside the opened-records ledger: 0.
Honest limit: investigation findings never move an allocation (EX-4), so the model's measurable effect is on which evidence is cited and on the text, not on the decision. The one place a model decision moved money was a defect: in this run the model read case_293's two-option menu as one quoted block and the resolve call sided with it (EX-10); the shipped output settles disputed parse fields with `PARSE_CONFLICT_POLICY=template_wins` (D-19).

## What was measured, rejected and why (final)
- **ADAPT/scanner agreement with the model's parse:** 495 of 500 requests agreed on every facet (99.0%); 3 were resolved (case_293, case_490, case_592); 2 had no template to compare (model_only); 0 unresolved.
- **Noise floor:** a cold rerun of the 37 worked plans changed 0 rows in allocations, unallocated, metrics and refs; only wording moved (code/evaluation/noise.md).
- **Optimality:** the certificate passes on 500 of 500 rows; the verifier gives PASS on 500 of 500.
- **Holdout:** 5 of 5 on allocation and unallocated, scored once.
- **Rejected:** letting investigation findings choose funding (a model verdict must not move money, EX-4); raising the step cap to clear 3 flagged rows (cost and no evidence it changes a decision); the `PARSE_CONFLICT_POLICY` experiment (cannot meet its keep rule, D-15); a single holistic judge (failed calibration, replaced by decomposed checks).
- **Limits to state plainly:** the model's measurable effect is on which evidence is cited and on the wording, not on the decision; judge calibration is optimistic; pairwise it still prefers the worked plans on most samples; case_570's placement note is visible to the model but no gate reads it (EX-5); the 500 verifier verdicts are deterministic checks of the same engines' rules, so they share the design's blind spots (the isolation and brief gaps were found by a self-run attack list in the builder session, not by the verifier, and no independent reviewer session was run).

## Final numbers and the three weakest points (T7)
- `output.csv` sha256 `9b6e47ccb5cdf86d820431524e8fbdae9d7b3a9bd6c457c0e2e2da297e9ae0e4`; verifier PASS 500, 0 contract errors; optimality 500/500; 0 model-failure flags (5 flags, all investigate loop-cap hits); unread media 0; double run identical; metamorphic suite 0 violations including the reversed-tables shuffle; 183 tests pass.
- Hand check of five rows (`evaluation/hand_check.md`): case_71, case_121, case_126, case_83, case_59 pass cutoff, authority tier, eligibility, ids opened, numbers traced and comparison cited. It found one real gap in the first pass, which was fixed with the user's approval after the freeze (D-20: 72 analyzed comparisons were not cited in `evidence_refs_json`).
1. **The model does not move money.** Findings are advisory (EX-4). A judge who asks "what does the model decide?" gets: parse, evidence choice and wording, not the allocation. The defensible reason is that every number must be reproducible, but it is a weaker agent than one whose findings gate funding.
2. **Parse conflict handling is fragile.** EX-10: for a booking reading with no count, any exact quote of the request counts as support, so a wrong model reading can win the resolve call. The shipped output avoids it with a config switch, not a code fix; 1 row of 500 was affected in the fresh run.
3. **Reproduction depends on the shipped replay cache.** The models reject temperature 0, so a cold run gives different wording (the cache is 11,631 files, 38 MB, shipped on purpose). A cold run costs about $17 and 59 minutes, and two cases that share a prompt get the later wording in a replay.
