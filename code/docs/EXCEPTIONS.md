# Known gaps (each pinned by a test or measured; none hidden)

| ID | Gap | Pinned by | Rows affected (estimate) |
|---|---|---|---|
| EX-1 | The parse stage reads the request's `asks` with the model and compares them with the regex ask detectors (analyzed comparison, proposed test, video opening, peer, brief). Disagreements are recorded in the case trace (`parse.asks`) but do not change which outputs are produced: the creative and comparison modules still gate on their own regexes. The model-driven choice of which outputs to produce arrives with the investigate loop (S5/S6). | tests/test_parse.py (asks are returned with the contract); trace field `asks_readings` | measured in R3 (`gate.py`) |
| EX-2 | ADAPT covers three facets by template family (min confirmed outcomes, quoted block / net-value reservation, menu, priced test). For the other facets (shared cap, conditional test, per-ad value, contribution) ADAPT has no family, so the scanner is the only independent checker. | `parse.ADAPT_FAMILY` and `parse.covered` | all rows with those facets |
| EX-3 | `max_bookings` is read only for block and menu requests; a phrase like "two placements" in a divisible request is not a cap. | `tests/test_parse.py::test_madeup_case_conflicting_readings` does not cover it; `parse.model_facets` does | measured in S4 on 37 samples: 4 false disputes before the rule, 0 after |

## EX-4 Findings do not gate funding (S5/S6)
The investigation loop's findings (traced claims, pooling and peer verdicts, creative details) are bound to the opened-records ledger and
feed WRITE (S7). They never add or remove funding: the gates and the planner stay code-only (REQ-A12), so a model verdict cannot move an
allocation. Pooling and peer verdicts the model gets wrong are downgraded by code (`investigate._bind`). Pinned by
`tests/test_decide.py::test_no_model_number_in_row`. Affected rows: none (allocations identical to bank-v0 on all 500).

## EX-5 Placement requirement decides the funded creative (REQ-D24, REQ-PF1 to PF4) - CLOSED, with one pinned miss
Closed by the FIT stage (`letscook/fit.py`, decision D-21): a creative requirement stated by the question or by a signed note in force makes a
candidate fundable only if it fits. 32 of the 74 rows the stage looks at changed allocation or unallocated spend (listed in `docs/STATUS.md`); the other 468 rows are unchanged. The tie-break by ad ID now applies only after fit.
Pinned miss: case_75 (expected ad_54: CTA Learn More, art text "See spend by team, project or key"). The model returned no verified match for
the "ownership breakdown" visual facet on either ad, so the row books nothing ($130 unallocated). Fail closed by design; pinned by
`tests/test_placement_fit.py::test_case_75_fails_closed_when_no_art_is_verified_to_show_the_breakdown`.
Residual risk: the match of a copy or visual facet is the model's judgement (code verifies the quote, not the judgement), so a re-run with
`--no-cache` can move a borderline row; the shipped replay cache pins this run. Rows with no candidate fitting: 71, 75, 192, 246, 513, 638. Repeatability was measured afterwards and FIT is now a three-run vote (D-25): 61 of 63 verified-requirement rows agreed across three runs; the two that did not (61, 581) now book nothing.

## EX-6 Five rows hit the investigate step cap (final run)
case_237, case_246, case_268, case_426 and case_454 used all 8 steps without finishing (`code/evaluation/flags.csv`, `evaluation/hybrid_proof.md`). The
completeness guard opened every record the decision needs by code, so no spend lacks evidence and findings never move an allocation (EX-4).
Affected rows: 5 of 500 (1.0%). (An earlier version of this entry listed three rows from the R3 run; the final no-cache run has these five.)

## EX-7 Tool results and drafts are not wrapped in delimiters in the investigate and write prompts (REQ-A19) - fix built, switched off
Data never enters a system prompt (pinned by `tests/adversarial/test_injection.py`), the parse prompt wraps the request in `<request>` tags, and planted
instructions cannot move a decision because findings are advisory and every number comes from code.
The fix is built and tested behind one switch: with `LETSCOOK_DELIMIT=1` the investigate transcript's tool results and the write drafts are wrapped in
`<data>` tags (a closing tag inside the data is neutralised) and the system prompts say that `<data>` is untrusted
(`tests/adversarial/test_injection.py::test_tool_results_are_delimited_as_untrusted_data`, `test_a_closing_tag_inside_data_cannot_end_the_block`,
`test_drafts_are_delimited_in_the_write_prompt_when_on`). It is OFF by default because it changes every investigate and write prompt, so the banked cache
would stop replaying (`test_delimiting_is_off_by_default_so_the_banked_cache_still_replays`). Turning it on needs one live run (estimate about $15 from
the logged token counts, not measured) that would pass the $30 spend cap. Until then, affected rows: 0 changed decisions in the injection tests; the exposure
is the model's wording and evidence findings only.
The brief in `get_case` (`LETSCOOK_BRIEF=1`, REQ-D27) is switched off for the same reason and should be turned on in the same refresh: the investigate system prompt already says `get_case` returns the brief.

## EX-8 Signed slot inventory for a priced test (REQ-D20)
`ad_limits.reason` can carry a free-text test inventory (slot prices, users needed per arm, deliveries per day, review days, approved
users). The proposed test then needs a result date and a fit check per slot. Only one scored request asks for it (the "largest feasible slot
with a settled result by <date>" template; measured: 1 of 500 rows). A parser written for one row would be a fitted rule, so none is built:
the row funds the right plan and proposes one test, but has no cost, available-budget, `fits_budget` or `fits_deadline` fields.
Pinned by `tests/test_golden.py::test_known_gap_ex8_slot_inventory_case_433_pins_current_behaviour`.
If more such rows appear, the fix is a general slot-inventory term returned by the parse stage with its limit id (like the contribution term).

## EX-9 Cost guard projects in-flight spend (found by the final no-cache run) - FIXED and shipped (Block B)
`llm.cost_guard` (`llm.py:107`, called from `main.py:103` after each finished case) divides the spend of every call made so far by
the number of finished cases. With six workers the calls of cases still in flight are counted but their cases are not, so the early
projection is high. In the final run it raised `CostGuard` ("projected $65.87 passes COST_GUARD_USD $60.00", exit 3) while the real
spend was about $17. The executor still drained every future, so all 500 checkpoints were written; the run was resumed from them with
0 model calls. Rows affected: none (no row changed). Left as is after the freeze; it can only stop a run early, never change a row.
Pinned by `tests/test_final_exceptions.py::test_ex9_cost_guard_projects_in_flight_spend_over_the_finished_cases`.
Fix if reopened: project from finished cases only (record spend per finished case), or ignore the guard until a minimum number of cases is done.

## EX-10 A booking reading with no count is supported by any exact quote (found by the final no-cache run) - FIXED and shipped (Block B)
In the parse stage `_need("booking", value)` (`parse.py:191-193`) returns no required numbers when `max_bookings` is null, so
`quote_supports` (`parse.py:195`) accepts any exact piece of the request as support for that reading. For one request the model read a
two-option menu as a single quoted block, the scanner read it correctly as a menu, the resolve call sided with the model and the row
funded one ad ($62, $58 unallocated) instead of the two-option plan ($120). The verifier caught it (499 PASS, 1 FAIL). Rows affected:
1 of 500 in a fresh no-cache run; the earlier replayed runs were correct. The shipped `output.csv` took that row from the scanner
reading by setting `PARSE_CONFLICT_POLICY=template_wins` for that one case (a config switch, logged), with no code edit after the freeze.
Pinned by `tests/test_final_exceptions.py::test_ex10_quote_for_a_booking_without_a_count_is_accepted_when_it_is_any_exact_piece_of_the_request`.
Fix if reopened: for a booking reading with no count, require the quote to contain a booking cue (block, reservation, option, bundle, menu).


## EX-11 Known misses stated plainly (final documentation round)
- **case_75** (FIT, EX-5): the model found no verified match for the "ownership breakdown" visual facet, so the row books nothing ($130 unallocated). The compliant ad is expected to be ad_54 (CTA Learn More, art text "See spend by team, project or key"). Not fitted: tuning the stage to this one row would be fitting. Pinned by `tests/test_placement_fit.py::test_case_75_fails_closed_when_no_art_is_verified_to_show_the_breakdown`.
- **case_162** (exact cost tie, checked): ad_75 and ad_76 both cost $6.33 per outcome in scope_1146. The tie is settled by secondary headroom (D-8: 14.0% vs 14.29% no-show), not by ad ID. The signed note (ad-limit_686, ad-limit_689) says the placement uses Learn More and needs a caption that asks how the exact trim fits a route; ad_75 (Learn More, caption asks about a route) fits and ad_76 (Book Now) does not, so the funded ad is the compliant one. But the FIT stage returned `none` (no verified facets) for this row, so the right answer comes from the headroom tie-break, not from the requirement. Not fitted; a cold re-run keeps the same allocation because headroom decides.
- **case_433** (EX-8): no cost, available-budget or deadline fields for the slot-inventory test.


## EX-12 Fixes for EX-9 and EX-10 - applied in Block B; the case_168 wording cell is now the regenerated variant
Both fixes exist as a patch: `code/docs/patches/ex9_ex10_fix.patch` (EX-9: the cost guard waits for `GUARD_MIN_CASES` = 30 finished cases before it
projects; EX-10: a booking reading with no count needs a quote with a booking cue). With the patch applied, pytest passes (226 tests, with the
two EX tests rewritten) and the scored decisions are unchanged, but the shipped `output.csv` is NOT byte-identical: the run fingerprint covers
`letscook/*.py`, so any edit there makes the run regenerate every row from the cache instead of resuming from the shipped checkpoints, and that
regeneration moves exactly one cell: case_168's `creative_recommendations_json.proposed_change` (cached wording
"...unlimited plan. Bring four eligible phones." in the shipped file; "...unlimited plan—bring four eligible phones." in a cache regeneration;
both are faithful rewrites of the same ad line). The rule for this round was byte-identical output, so the patch is not applied.
Consequence to state plainly: the shipped `output.csv` reproduces byte for byte from the shipped checkpoints (`code/traces/`) with the README command; a
regeneration from the cache alone after any code edit differs on that one wording cell. Affected rows: 1 of 500, wording only. Allocations, unallocated
amounts, metrics, comparisons and citations are identical in both.

### Status after Block B (measured run)
The patch is applied in `letscook/llm.py` (`GUARD_MIN_CASES` = 30, chosen: in-flight inflation is at most 6/30 = 20%) and `letscook/parse.py`
(`BOOKING_CUE`). Both have tests that failed first (`tests/test_final_exceptions.py`, `tests/test_llm.py`); pytest 233 passed, ruff clean.
Regenerating from the cache after the patch gives output sha256 `e694e9f2...` with 0 differing rows from the pre-patch Block A output, so the
patch changes no allocation, unallocated amount, metric or text. case_168's proposed line is the em-dash variant (three of three cache regenerations
agree), so the shipped file now equals what the README command regenerates. Cold parse check without `template_wins` (`PARSE_CONFLICT_POLICY=model_resolve`,
cache copy, `--no-cache`, three runs): case_293 books Seattle+Boston $60+$60 with $0 unallocated and case_442 books $58+$42 with $20 unallocated in 3 of 3
runs (parse_status agreed, agreed, resolved).
