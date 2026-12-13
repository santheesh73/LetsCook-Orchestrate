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

## After R3: where the model is called, what it decides, what code checks (measured on the full 500-row run)
| Stage | Model decides | Code checks | Calls / cost (this run) |
|---|---|---|---|
| PARSE | reads each request into a contract (booking style, minimums, shared caps, per-ad values, test price, contribution terms) | scanner and ADAPT re-parse independently; disagreement goes to one resolve call that must quote the source; unresolved fails closed | 6,041 calls, $2.58 (5,353 replayed from cache) |
| INVESTIGATE | which records to open (up to 8 steps) and which claims, pooling and peer verdicts to report | findings must cite ledger ids or are dropped; pooling needs a quote from the assignment note; peer verdicts are checked against goal, audience, placement, window | 7,753 calls, $14.77 |
| DECIDE | nothing | gates, planner, optimality certificate (500/500 pass) | none |
| WRITE | wording of rationale, creative reasons and comparison findings | numbers, quotes, statuses and record ids must come from the draft or the ledgers; one retry, then flag | 7,869 calls, $0.24 (mostly cached) |
Wall time: 2,670 s (44.5 min, 6 workers) for the first full run with investigate live; a replay plus 31 retries took 141 s. Parse and write were replayed from cache in that first run, so a fully cold run would take longer.
Measured: 497 of 500 parses agreed across model, scanner and ADAPT (99.4%), 3 were resolved by a quoted span, 0 unresolved. 31 investigate answers came back empty on the first pass and were retried with a larger budget; 3 rows still hit the 8-step cap and are flagged (case_237, case_557, case_595). Of 4,348 cited records, 223 (5.1%) were opened only by code, so the model is doing the investigating.
Honest limit: investigation findings never move an allocation (EX-4), so the model's measurable effect is on which evidence is cited and on the text, not on the decision.

## What was measured, rejected and why (final)
- **ADAPT/scanner agreement with the model's parse:** 497 of 500 requests agreed on every facet (99.4%); 3 were resolved by a quoted span; 0 unresolved.
- **Noise floor:** a cold rerun of the 37 worked plans changed 0 rows in allocations, unallocated, metrics and refs; only wording moved (code/evaluation/noise.md).
- **Optimality:** the certificate passes on 500 of 500 rows; the verifier gives PASS on 500 of 500.
- **Holdout:** 5 of 5 on allocation and unallocated, scored once.
- **Rejected:** letting investigation findings choose funding (a model verdict must not move money, EX-4); raising the step cap to clear 3 flagged rows (cost and no evidence it changes a decision); the `PARSE_CONFLICT_POLICY` experiment (cannot meet its keep rule, D-15); a single holistic judge (failed calibration, replaced by decomposed checks).
- **Limits to state plainly:** the model's measurable effect is on which evidence is cited and on the wording, not on the decision; judge calibration is optimistic; pairwise it still prefers the worked plans on most samples; case_570's placement note is visible to the model but no gate reads it (EX-5); 10 requirement tests are not written yet.
