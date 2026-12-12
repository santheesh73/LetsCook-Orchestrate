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
