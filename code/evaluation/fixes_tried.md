Fixes tried, including ones replaced or not run (no git commit was reverted; these are designs that failed their own gate and were changed):
- Parse facets `mode`, `max_bookings`, `allow_partial` disputed separately: the model and scanner disagreed inconsistently. Replaced by one composite `booking` facet (S4).
- The model read "one more block" (net value, divisible) as complete blocks and changed 6 allocations. Fixed by defining complete blocks in the parse and resolve prompts; final diff 0 rows (S4).
- One holistic AI judge: detected 8% of missing asks and 27% of number/status errors. Replaced by decomposed binary checks, each trusted only at 0.9 detection and 0.1 false alarms (R2-3).
- Wording calls with a 300-token output budget returned empty answers on some drafts. Replaced by one retry with a larger budget, then a flag (S7, R3, R4).
- A step cap of 8 left 3 rows unfinished (case_237, case_557, case_595); kept as flagged rows (EX-6) rather than raising the cap.
- `PARSE_CONFLICT_POLICY` experiment: not run, it cannot meet its keep rule (DECISIONS D-15).
- Investigation findings feeding the planner: rejected; they stay advisory so a model verdict cannot move money (EX-4).
