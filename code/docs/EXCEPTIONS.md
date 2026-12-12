# Known gaps (each pinned by a test or measured; none hidden)

| ID | Gap | Pinned by | Rows affected (estimate) |
|---|---|---|---|
| EX-1 | The parse stage reads the request's `asks` with the model and compares them with the regex ask detectors (analyzed comparison, proposed test, video opening, peer, brief). Disagreements are recorded in the case trace (`parse.asks`) but do not change which outputs are produced: the creative and comparison modules still gate on their own regexes. The model-driven choice of which outputs to produce arrives with the investigate loop (S5/S6). | tests/test_parse.py (asks are returned with the contract); trace field `asks_readings` | measured in R3 (`gate.py`) |
| EX-2 | ADAPT covers three facets by template family (min confirmed outcomes, quoted block / net-value reservation, menu, priced test). For the other facets (shared cap, conditional test, per-ad value, contribution) ADAPT has no family, so the scanner is the only independent checker. | `parse.ADAPT_FAMILY` and `parse.covered` | all rows with those facets |
| EX-3 | `max_bookings` is read only for block and menu requests; a phrase like "two placements" in a divisible request is not a cap. | `tests/test_parse.py::test_madeup_case_conflicting_readings` does not cover it; `parse.model_facets` does | measured in S4 on 37 samples: 4 false disputes before the rule, 0 after |
