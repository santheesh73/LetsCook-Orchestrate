# Live OpenAI evaluation (cold cache)

Every model call below went to OpenAI (empty response cache). Numbers, allocations and metrics are computed by code; the model only shortens text and rewords creative reasons.

## 1. Worked plans (37 labelled real requests)

| run | allocations | unallocated | decision-metric entries |
|---|---|---|---|
| cold live A | 37/37 (100%) | 37/37 (100%) | 270/270 (100%) |
| cold live B | 37/37 (100%) | 37/37 (100%) | 270/270 (100%) |
| code-only (no model) | 37/37 (100%) | 37/37 (100%) | 270/270 (100%) |

## 2. Nondeterminism: does the model change anything that matters?

| set | cases | allocations + unallocated + decision metrics identical A vs B | same vs code-only | creative entries identical A vs B | creative recommendations: same ad/element/reference A vs B | rationale text identical A vs B | rationale = code text | rationale shortened by model |
|---|---|---|---|---|---|---|---|---|
| worked plans | 37 | 37/37 | 37/37 | 36/37 | 37/37 | 17/37 | 20/37 | 16/37 |
| scored subset (every 8th) | 63 | 63/63 | 63/63 | 59/63 | 63/63 | 15/63 | 3/63 | 60/63 |

The model rewords only the `reason` text of creative entries and shortens rationales, so text differs between runs; allocations, money and metrics must not.

## 3. Independent verifier on the cold outputs (shares no code with the agent)

| output | verdicts |
|---|---|
| worked plans, cold A | PASS 37 | WARN 0 | FAIL 0 |
| worked plans, cold B | PASS 37 | WARN 0 | FAIL 0 |
| scored subset, cold A | PASS 63 | WARN 0 | FAIL 0 |
| scored subset, cold B | PASS 63 | WARN 0 | FAIL 0 |

## 4. Adapter: deterministic vs nondeterministic input (all 500 scored questions)

Rule/ask clauses: exact template 1031, near template 1, residual 80 (deterministic share 92.8%).
Residual rule clauses sent to the live compiler: 50 in 38 requests.

- Compiler returned constraints for 3 requests (4 constraints); every span was a substring of its question: True.
- The compiler marked 36 of 38 requests as having a HARD unresolved clause; the regex scanner marks 0. Hard-unresolved means fail closed (no allocation), so wiring the compiler in as it is would be over-conservative; the agent therefore uses the scanner contract and the compiler is advisory only.
- Unit disagreement: for a 12% uninstall cap the compiler returned 0.12 (a fraction) while the scanner stores 12 (percent). Any use of compiler output needs a unit check.

