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

## EX-5 case_570 placement note (REQ-D24)
A signed placement note (caption-only forbids attached video) decides the label's winner; the planner still ranks by the tie-break.
The model can see the note through `get_limits` (pinned by `tests/test_investigate.py::test_placement_note_visible_to_model_case_570`) but
no gate reads it yet. Estimated affected rows: 1 of 500 (the labelled case); not fitted.

## EX-6 Three rows hit the investigate step cap (R3)
case_237, case_557 and case_595 used all 8 steps without finishing. They are flagged in `code/evaluation/flags.csv`; the completeness guard opened every
record the decision needs by code, so no spend lacks evidence and their allocations match bank-v0. Affected rows: 3 of 500 (0.6%).
