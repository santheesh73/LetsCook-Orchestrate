# Interview prep: Let's Cook (written 2026-12-12; mock interview NOT run, participant does it later)

All line numbers are in `code/letscook/` unless a path says otherwise. Figures are MEASURED from the current repo unless labelled otherwise.

## 1. Design story in six points
1. **Problem.** 500 requests: decide which ad variants to fund, in which scope, how much, using only evidence dated on or before `as_of`; leave unsupported money unallocated.
2. **Code decides, model never produces a number.** Every dollar and metric comes from SQLite via `evidence.py` and `planner.py`; each carries a citation (`claims.py`, `ordering.py`). A technical failure is `execution_status: failed`, never a business decision (`agent.py:107-117`).
3. **Evidence authority.** Outcome reports and ad limits have tiers (signed beats plain; dashboard exports excluded; provisional loses to signed). This flips a funded ad in `case_323`.
4. **Planner by mode.** Greedy fill by cost per outcome (`planner.py:32`), net value, volume, quoted-block enumeration (`planner.py:50`), menu enumeration (`menu.py:89`), shared caps and worst-case cohorts (`tolerance.py`). Unresolved hard rules fail closed.
5. **Words.** Sentences are rendered by code from claims (`renderer.py`); `gpt-6.1-sol` may only shorten the rationale, accepted only if it adds no number and keeps IDs, places and key figures (`wording.py:87`), else the code text is used.
6. **Proof.** An independent verifier (`code/evaluation/`, imports nothing from `letscook/`) checks budget identity, caps, limits, citations, re-derived funded cells, and ask coverage; a metamorphic suite (late report, dashboard export, other-campaign noise, ineligible scope, tightened cap, raised budget, row shuffle) and a calibrated decomposed judge sit on top.

## 2. Constants sheet (what, value, why, where)
| Constant | Value | Provenance | Where |
|---|---|---|---|
| Excluded outcome definitions | start with "operational dashboard export" or "dashboard placeholder" | data: rolling exports include duplicates (e.g. `delivery_1061`: 27) | evidence.py:9 |
| Signed tier prefixes | signed, final, reconciled | data: measurement_definition wording | evidence.py:10, :15-20 |
| Excluded ad-limit reasons | "next allocation window", "next release for", "next-cycle", "not approved for the current booking" | data: those limits do not apply to the booking | evidence.py:11-12, :23-30 |
| Limit tier | provisional/earlier = 2 (loses), signed/current/approved/updated/revised = 1; latest within best tier | kickoff contract, verified on data | evidence.py:23-30, :93-104 |
| Report usability | `reported_on <= as_of`; ad limit also `effective_on <= as_of` | problem statement (no future evidence) | evidence.py:63-77, :93-104 |
| Limit comparison | rate compared unrounded, inclusive at the limit | kickoff 3.3; worked plans | metrics.py:26-29 |
| Metric rounding | 2 dp, Python `round` | matches worked plans on .xx5 values | metrics.py:7-8 |
| Uncapped cell | no scope cap and no ad limit: budget is the cap | participant decision, 58 cells in 44 cases, none has an ad_limits row | planner.py:17-24 |
| Block projection | floor(price x outcomes / spend + 1e-9) | question text; epsilon guards float error | planner.py:85-86, blocks.py:20 |
| Block net value | projected x (signed contribution - incentive) - price | question text; contribution from the signed limit | blocks.py:17-26, planner.py:10 |
| Greedy order | score, then headroom, outcomes, ad, scope | kickoff 3.5 tie-break | planner.py:27-29 |
| Min confirmed outcomes | "at least N confirmed outcomes before funding" | scanner family (40 scored questions) | scanner.py:9 |
| At most N bookings | at most / no more than / up to N + block or booking | scanner | scanner.py:10 |
| Block wording trigger | complete block, no partial block, full-budget alternative, reservation price | scanner | scanner.py:6 |
| Menu cap pattern | "N% ... cap in every funded market" | the 2 menu questions | menu.py:99-100 |
| Tolerance | each unresolved item adds at most one failure; worst case compared with `+1e-9` | tolerance.py docstring | tolerance.py:1, :34 |
| Template near-match | difflib ratio >= 0.9 with identical slot set | design choice, flagged needs_check | adapter.py:107 |
| Wording limits | at most 460 chars and no longer than the draft; no new number | measured median 207 chars vs worked 171 | wording.py:58 |
| Test element keywords | opening/hook -> opening shot; copy/headline -> copy wording; CTA; image; language; video | sample proposals' vocabulary | comparisons.py:41-46 |
| Default held-fixed | audience, placement, offer, CTA, spend per arm | kickoff 3.6 | comparisons.py:47 |
| LLM price and cap | $2.00 in / $10.00 out per 1M tokens, cap $30 (`LLM_BUDGET_USD`) | participant confirmed | code/config.example.env, llm.py:28, :89-104 |
| Judge trust rule | detection >= 0.9, false alarms <= 0.1, n >= 10 | kickoff 3.11 | code/evaluation/judge.py |
| Models | gpt-6.1-sol (wording), gpt-6.2-sol (vision digests, judge) | participant provided, listed on the account | code/config.example.env |

## 3. Walkthroughs (all from `output.csv`)
**case_470: no spend.** Net-value reservation, budget $135. Two full-budget blocks: ad_101 projects floor(135 x 144 / 988.47) = 19 outcomes, net 19 x ($5.85 - $0.60) - $135 = -$35.25; ad_102 projects 14, net 14 x ($7.10 - $0.60) - $135 = -$44.00. Contributions come from the signed limits ad-limit_740 and ad-limit_742. Both are negative, so nothing is booked, `allocations_json` is `[]` and unallocated is $135. Decision reason is objective, not gates (both passed the gates).
**case_323: signed supersession.** `delivery_1061` has four outcome reports: 129 plain, 23 signed, 13 signed replacing the cumulative snapshot, 27 dashboard export. At this `as_of` the replacement is in force, so ad_01 uses 13 (cost per outcome $8.60) and ad_05 ($111.83 / 17 = $6.58, 9.62% rejection) is funded $120. The 27 is excluded by definition; 129 is outranked by the signed tier. In `case_164` the replacing 13 arrives after `as_of`, so the signed 23 stands.
**case_293: portfolio menu.** The question defines options (Seattle $60 -> 12 orders, 3 uninstalls of 20 installs; Boston $60 -> 8 orders, 1 of 20; a bundle) with a 10% limit on the combined rollout. Seattle alone is 15% and fails; Seattle + Boston is 4/40 = 10% and passes inclusive. `menu.py` enumerates subsets under max uses, exclusions, budget, caps and the combined limit and picks the most orders: $120 and 20 projected orders. `case_442` adds a 12% cap in every funded market, so Seattle fails per market and the bundle ($100, 17 orders, $20 unallocated) wins.

## 4. Stated limitations
1. **No model-driven tool loop.** Numbers must stay deterministic and cited, so the model cannot choose tools or amounts. Cost: an architecture rubric that expects a loop will score this lower.
2. **Judge calibration is optimistic.** Prompts were tuned once on the same gold set; only causal-overreach meets the trust rule (n=37). Ask coverage 1.00 detection but 0.11 false alarms; number binding 0.82. Hand-check of 10 flagged asks found 0 real misses.
3. **Pairwise loses to the worked plans** (2 ours, 33 theirs, 2 ties on the 37 samples), mainly on calculators scored questions almost never ask (next dollar, per dollar, pooled counts) and on terseness.
4. Proposed tests used a generic arm label in 111 rows until fix 2 (see log).
5. Cold-run noise of the wording layer is unmeasured; replay is exact only from the cache (the sol models reject temperature 0).
6. The top-100 template review is waiting on the participant.

## 5. Likely questions (short answers)
1. *Why no model-driven agent loop?* Money must be reproducible and auditable; a loop picking tools would add variance with nothing to gain, since the decision is an optimisation over known records.
2. *Where can the model change a number?* Nowhere. It can only shorten text, and `wording.py:87` rejects any draft that adds a number or drops a key figure or ID.
3. *How do you stop future leakage?* Every query filters `reported_on <= as_of` (and `effective_on` for limits); the metamorphic "late report" mutation must leave the row unchanged (0 violations on 125 cases).
4. *How do you pick among conflicting outcome reports?* Drop dashboard exports and placeholders, prefer signed/final/reconciled, take the latest in the tier (`evidence.py:63-77`).
5. *What is greedy's guarantee?* Caps are laminar (cell, scope, shared group), so filling by unit value is optimal for linear objectives; the verifier checks a certificate that no passing cell with room is left unfunded.
6. *How are blocks handled?* Enumerate every feasible set of whole blocks, project floor(price x outcomes / spend), value by objective, tie-break lower cost (`planner.py:50`).
7. *What does fail closed mean here?* An unresolved hard rule allocates nothing, states why and marks `decision_status: unresolved`; technical failure is `execution_status: failed` (`agent.py:107-117`).
8. *Why are 58 cells budget-bounded?* No scope cap and no ad-limit row exist for them and the questions treat the budget as the bound; the participant decided this; it is documented in the README.
9. *Is the rationale model-written?* Code renders it from claims; the model may shorten it under binding checks; on any failure the code text is used.
10. *How do you know the verifier is not just agreeing with the agent?* It shares no code with `letscook/`, re-derives funded cells from raw SQLite with its own tier logic, and caught 100% of 9 kinds of corrupted rows with 0 false alarms on 500 clean rows.
11. *What changed when you found a bug?* Example: net-value price regex missed "$22 per qualifying unit for ad_09" so `case_36` funded the wrong ad; fixed, golden test added.
12. *What did the shared-cap finding change?* 18 questions state a cap over two ads together; 9 allocations exceeded it; applying it cut funding and raised unallocated by $15 in 9 cases (participant approved).
13. *How did you control cost?* Budget cap $30 in `llm.py`, content-addressed cache, 88 vision digests built once; about $9.4 total at $2/$10 per 1M tokens, no discounts applied.
14. *What would you do with more time?* Replace generic test arms with element-specific ones for every row, split the long functions, measure the cold-run wording noise, and review the template registry with a human.
15. *What do you not trust?* The judge's number-binding and status-honesty checks (below the trust rule), vision digests for fine detail, and the approximate log timestamps.
