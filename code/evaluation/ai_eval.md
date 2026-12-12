# AI evaluation status

**The LLM judge was not run.** No `OPENAI_API_KEY` was available in the build environment, so there is no
calibrated model judge, no pairwise comparison and no model-written text in `output.csv`.

What was run instead (all deterministic, no model calls):

- `evaluation.md`: one verdict per scored case from an independent verifier (budget identity, eligibility, caps,
  ad limits, funded cells re-derived from raw reports, citation dates, greedy optimality certificate, comparison
  and creative checks, claims check on every number in the rationale).
- `mutants.md`: the verifier was calibrated by corrupting good rows with code. Nine corruption types were
  detected 100% of the time with 0 false alarms on 500 clean rows.
- `metamorphic.md`: six invariants (late reports, dashboard exports, other-campaign noise, ineligible scope, tightened cap,
  raised budget) held on a 125-case sample.

Not covered by any of these: quality of creative reasoning (what a shot or image actually shows), tone, and
whether a proposed test is the *best* test. Those need the vision digests and judge described in the design
(`SOLUTION.md`) and remain future work.
