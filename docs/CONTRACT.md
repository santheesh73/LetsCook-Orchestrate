# CONTRACT (retrofit, agent-verified; the participant should confirm)

Drafted by draft_contract.py from `dataset/sample_output.csv`. Every field below is INFERRED from the sample.
Confirm each one against `problem_statement.md` and `AGENTS.md`, fix what differs, fill the TODO log
fields, then rename this file to `docs/CONTRACT.md` and say in the log that you checked it.

## Output columns (INFERRED, in order)

1. `case_id`
2. `allocations_json`
3. `unallocated_budget_usd`
4. `decision_metrics_json`
5. `creative_recommendations_json`
6. `comparisons_json`
7. `evidence_refs_json`
8. `rationale`

- Id column: `case_id` (INFERRED: first column unless --id-col)
- Id unique in sample output: yes (INFERRED)
- Rows: INFERRED: one output row per input row (37 input rows, 37 output rows, same ids).

## Allowed values (observed in sample, confirm against the statement)


- JSON-in-cell columns: {'allocations_json': 'array', 'decision_metrics_json': 'array', 'creative_recommendations_json': 'array', 'comparisons_json': 'array', 'evidence_refs_json': 'array'} (INFERRED)

## Log contract

From AGENTS.md: `log.txt` beside AGENTS.md, append-only, UTF-8, LF. SESSION START entry, then one entry per user turn with the labels
`User Prompt`, `Agent Response Summary`, `Actions`, `Context` (`tool=`, `model=`). Backfilled entries are marked approximate.
ASSUMPTION: `tool=` is `Claude Code` in newer entries and `Claude Code (cloud session)` in 17 earlier ones (5 entries use the short form). AGENTS.md says
append-only and preserve earlier entries, so those were not rewritten and no exact `tool=` expectation is enforced (`log_expect` is empty).
New entries use `tool=Claude Code`. Confirm with the participant.

## Required files and rules (from problem_statement.md and SUBMISSION.md)

- `output.csv` at the repo root: exact header above (equals `dataset/output.csv`), 500 data rows, one per scored `case_id`; each `_json` cell is
  an array of objects (`[]` when empty, `null` pending, `0` measured zero).
- `code.zip` (contents of `code/`): README with setup and run commands, evaluator, prompts, requirements, config template, scored traces,
  `evaluation/evaluation.md` (one verdict per scored case) and `evaluation/usage_report.md` (final full-run tokens and cost).
- `chat_transcript.zip`: `log.txt` plus `agent-trace.zip` at the root. Keep these three archives and `log.txt` out of version control.
- ASSUMPTION: the output rows do not need to be sorted by `case_id` (the CSV is written in request order); confirm against the statement.

```json contract
{
 "output": "output.csv",
 "id_column": "case_id",
 "columns": [
  "case_id",
  "allocations_json",
  "unallocated_budget_usd",
  "decision_metrics_json",
  "creative_recommendations_json",
  "comparisons_json",
  "evidence_refs_json",
  "rationale"
 ],
 "enums": {},
 "nonempty": [
  "case_id",
  "allocations_json",
  "unallocated_budget_usd",
  "decision_metrics_json",
  "creative_recommendations_json",
  "comparisons_json",
  "evidence_refs_json",
  "rationale"
 ],
 "inputs": "dataset/marketing_requests.csv",
 "justification_column": "rationale",
 "json_columns": {
  "allocations_json": "array",
  "decision_metrics_json": "array",
  "creative_recommendations_json": "array",
  "comparisons_json": "array",
  "evidence_refs_json": "array"
 },
 "log_path": "log.txt",
 "log_fields": [
  "tool",
  "model"
 ],
 "log_expect": {}
}
```
