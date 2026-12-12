# Template spot-check (15 of the top 100, checked by the author against the source sentences and the output)

Method: for each template, read the example sentence, the family the adapter assigns, and what the pipeline does with it
in `output.csv` for the cases that use it. This is the author's check, not the human review the registry still needs.

| # | template (shortened) | family | verdict | note |
|---|---|---|---|---|
| 3 | Require at least N confirmed outcomes before funding an unproven option | min_confirmed_outcomes | OK, documented deviation | applied to every candidate, not only "unproven" ones; allocation identical under both readings in case_43 |
| 4 | Use the available room in each approved market... | fill_available_room | OK | greedy fill to caps; verified by the optimality certificate on all 500 cases |
| 5 | Give the current rollout allocation and recommend a comparison if it addresses the question | test | OK, judgement | a test is proposed whenever the draft question names one; "if it addresses the question" is not evaluated separately |
| 11 | Account note: Recommend a follow-up creative test for AD only if the current cohort has a settled count of zero | client_need | **WRONG** | the condition is ignored: a test is proposed in all 20 cases, on the funded ad rather than the named ad. Where the named ad's count is pending, the condition is not met (pending is not settled zero) |
| 12 | Use the settled historical secondary rate to check eligibility | settled_secondary | OK | secondary snapshots are pending or settled with no conflicts |
| 17 | The shared cap covers AD and AD together | limit | **WRONG** | a portfolio cap stated only in the question text is not parsed; see the shared-cap finding below |
| 18 | The shared cap published and effective on DATE is USD | limit | **WRONG** | same finding: the latest dated amount at or before as_of is the binding total |
| 25 | Book at most one complete block at its signed amount | quoted_block | OK | max_bookings = 1 honoured by the subset enumeration |
| 27 | project whole qualifying outcomes ... rounding down | net_value_reservation | OK | floor projection verified by hand for case_59 and case_470 |
| 28 | The audited rate must be at least PCT | outcome_definition | label wrong, effect OK | it is a `>=` limit; the request's secondary_operator and secondary_limit_pct carry the same rule, so nothing is lost |
| 30 | Use at most one and leave the budget unallocated if neither offers positive net value | limit | label wrong, effect OK | handled by the quoted_block planner and the objective/gates reason split |
| 32 | A useful comparison requires at least USD of media per arm | test_price | OK | cost = 2 x price + fee, checked independently by the verifier |
| 34 | This request is to maximize the contribution... while preserving our service limit | limit | OK | context only; the objective comes from the request row |
| 36 | BRAND must commit today's budget for the PLACE ... rollout | (none) | OK | context sentence; no rule to emit |
| 85 | ...how would you test the second variant later? | test | OK | a proposed test is produced |

## Findings from the spot-check

1. **Shared cap in the question text is not applied (changes allocations).** 18 scored questions say "The shared cap
   covers ad_X and ad_Y together" and give dated cap amounts ("published and effective on ... is $N"). In 9 of them the
   current allocation exceeds the latest effective shared cap: case_82 (funds $125 against a $110 cap), case_207
   ($120 vs $105), case_221 ($130 vs $115), case_332 ($120 vs $105), case_333 ($150 vs $135), case_375 ($145 vs $130),
   case_392 ($140 vs $125), case_416 ($140 vs $125), case_523 ($120 vs $105). The other 9 sit exactly at the cap.
   The per-ad limits in `ad_limits` (for example 72 + 53 = 125 in case_82) do not encode the shared cap.
   **Not changed in this round**, because Fix Round 1 forbids allocation changes; it needs the owner's decision.
2. **Conditional test rule ignored (changes comparisons, not allocations).** 20 cases carry template #11; see above.
