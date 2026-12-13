# Output contract (R1)

Sources: `problem_statement.md` (PS), `dataset/output_json.md` (OJ), `SUBMISSION.md` (SUB), `AGENTS.md`, and the keys that
`dataset/sample_output.csv` actually uses (37 worked plans, counted below). The log/CSV skill contract with the machine-readable
JSON block stays at `docs/CONTRACT.md`; this file is the full field-level contract for the agent. Where they differ, `AGENTS.md`
wins, then PS/OJ, then this file.

## 1. File and format

| Rule | Source |
|---|---|
| `output.csv` at the repository root, produced only by `python3 code/main.py`; never edited by hand or patched row by row | SUB "Participants and coding agents must not edit it by hand" |
| Exact header, in order: `case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale` | PS "Required Output" table; `dataset/output.csv` |
| 500 rows, one per `case_id` in `dataset/marketing_requests.csv`, none missing or extra | PS "Input" |
| Each `_json` cell is a compact single-line JSON array of objects; `[]` when empty; UTF-8; LF line endings | PS "Required Output" ("Write each `_json` cell as an array of objects. Use `[]` when there are no entries"); OJ intro |
| `null` = a value you cannot report; `0` = a measured zero | OJ intro |
| `unallocated_budget_usd` is a number | PS table |

## 2. Columns and JSON keys (observed in the 37 worked plans)

| Column | Keys | Notes |
|---|---|---|
| `allocations_json` (59 entries) | `ad_variant_id`, `scope.scope_id`, `allocation_usd` | one entry per funded placement |
| `decision_metrics_json` (270 entries) | `ad_variant_id`, `scope.scope_id`, `primary{name,value,unit,status}`, `secondary{name,value,unit,status,operator,limit,meets_limit}`; extra: `spend_usd`, `qualifying_outcomes` (266), `secondary.numerator`/`denominator` (4) | every eligible ad x scope delivered by `as_of`, funded or not |
| `creative_recommendations_json` (7) | `ad_variant_id`, `element`, `proposed_change`; optional `reference`, `reason`, `source_id` | `ad_variant_id: null` for a new idea with no base variant |
| `comparisons_json` (9: 2 analyzed, 7 proposed) | `status`, `comparison_id`, `arms`, `varied`, `held_fixed`; analyzed: `finding`; proposed: `decision_rule`; priced: `estimated_cost_usd`, `available_for_test_usd`, `fits_budget` (`shortfall_usd`, `fits_deadline` per OJ when applicable) | arms/varied/held_fixed are lists of strings |
| `evidence_refs_json` (752) | `source_id`, `detail` | every ID must exist and be dated on or before `as_of` |
| `rationale` | free text | must name this case's records |

Metric names: `primary.name` is the request `objective`; `cost_per_outcome` value is spend / outcomes in USD (2 dp);
`net_value` is outcomes x (unit value - incentive) - spend; `max_confirmed_outcomes` is a count (unit `count`).
Secondary `unit` is `percent`, value 2 dp, `null` while pending.

## 3. Statuses, null and zero

| Status | Meaning (OJ "decision_metrics_json") |
|---|---|
| `confirmed` | the result has settled by the cutoff |
| `pending` | the result is still expected (NULL count or numerator) |
| `unavailable` | no usable value, e.g. a missing report or a zero denominator |
| `partial_window` | the value covers part of the measurement window |
| `projected` | the value comes from a forecast |

`meets_limit`: `true` pass, `false` fail, `null` when the evidence cannot establish either. A NULL count is pending, never zero.
Worked plans use only `confirmed` primaries and `confirmed`/`pending` secondaries.

## 4. What must reconcile

- Sum of `allocation_usd` + `unallocated_budget_usd` = `budget_usd` (tolerance 0.01).
- Test costs never enter `unallocated_budget_usd` (PS "When to use an A/B comparison": "`unallocated_budget_usd` is calculated from the rollout allocations alone").
- Per-scope totals <= scope cap; per cell <= the ad limit in force; no funding where the limit is $0.

## 5. When a cell is `[]`

- `creative_recommendations_json`: when the question asks for no creative change, peer idea or brief (7 of 37 worked plans have entries).
- `comparisons_json`: when no completed comparison is relevant and no test is asked (9 entries across 37 plans).
- `allocations_json`: when nothing passes the gates or the objective says not to book (e.g. both reservations negative).
- `decision_metrics_json` and `evidence_refs_json` are non-empty whenever any eligible cell delivered by `as_of`.

## 6. Conditional rules quoted from the sources (every sentence with unless / only if / only when / when / except / never / must)

| Quote | File, heading |
|---|---|
| "Use an A/B comparison that holds the audience, placement, and offer fixed when you want to isolate a change in the creative. When variants differ in several ways, use the result to compare the full ads. Give a specific element credit only when the comparison isolates it." | PS, "When to use an A/B comparison" |
| "For a language comparison, check both the language of the ad copy and the audience's language setting." | PS, "When to use an A/B comparison" |
| "When the request gives test prices, add the cost of both arms and any one-time fees. Compare that estimate to the budget left after the rollout you recommend. If the request gives a date for using the result, include the time needed for both delivery and reporting." | PS, "When to use an A/B comparison" |
| "Base today's allocation on the evidence available by `as_of`." | PS, "When to use an A/B comparison" |
| "If a detail in the creative changes your decision, cite the exact timestamp, image detail, or line of copy." | PS, "Match the creative to the placement" |
| "When the request depends on which portion played, include the window's bounds." | PS, "How to use creatives and peer ads" |
| "Use supplied peer performance as a benchmark only when the goal, audience, and measurement window are comparable." | PS, "How to use creatives and peer ads" |
| "When a request asks for a new creative, give the client a brief they could use to make it." | PS, "How to use creatives and peer ads" |
| "`unavailable` means there's no usable value at the cutoff, for example when a report is missing or a denominator is zero." | OJ, "decision_metrics_json" |
| "Set `meets_limit` to `true` for a pass, `false` for a fail, or `null` if the evidence can't establish either." | OJ, "decision_metrics_json" |
| "Use a `null` ad ID for a new idea with no base variant. When a timestamp, image detail, or line of copy matters, put it in `reference` and cite the source in `evidence_refs_json`." | OJ, "creative_recommendations_json" |
| "If an arm spans several deliveries, identify the deliveries and report the combined result when the evidence supports pooling them." | OJ, "comparisons_json" |
| "For a proposed test, set `status` to `proposed`, use a `null` comparison ID and short arm names, and put the result that would make you switch in `decision_rule`." | OJ, "comparisons_json" |
| "If the request gives prices, include `estimated_cost_usd` ... `available_for_test_usd` ... and `fits_budget` ... Include `fits_deadline` only when the request gives a deadline for the test result." | OJ, "comparisons_json" |
| "Participants and coding agents must not edit it by hand, patch individual rows..." | SUB, "output.csv" |

## 7. Data rules the sources do not spell out (verified on this dataset; see `docs/STATUS.md`, `code/SOLUTION.md`)

- Outcome authority: exclude definitions starting "Operational dashboard export" or "Dashboard placeholder"; prefer signed / final / reconciled over plain; latest within a tier.
- Limit authority: usable when `effective_on <= as_of` and `reported_on <= as_of`; exclude "next allocation window", "next release for", "next-cycle", "not approved for the current booking"; provisional / earlier rank below signed / current / approved.
- Only ads with `ads.campaign_id = request.campaign_id AND ad_source = 'campaign'` can be funded; peer ads are never funded.
- Cells with neither a scope cap nor an ad-limit row are bounded by the budget (owner decision, R1 DECISIONS D-3).
