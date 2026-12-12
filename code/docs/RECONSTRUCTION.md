# Reconstruction analysis (R0): Let's Cook today vs "the model investigates, code proves"

Read-only analysis of `code/letscook/` at tag `bank-v0` (branch commit after `19acf0d`). Line numbers are for that commit.
Baseline: pytest 64 pass; `main.py --sample` 37/37 allocations, 37/37 unallocated, 270/270 metric entries (`compare_samples.py`);
`output.csv` 500 rows, 0 failed, md5 `2470a543da5df010062774c31532877c`; verifier PASS 500. Per-column scores for the 37 samples are
saved in `code/evaluation/baselines/bank-v0.json` (`code/evaluation/score.py`, new, the only code added in R0). Output copies are
kept untracked in `banked/bank-v0/`, because AGENTS.md keeps generated submission files out of version control and wins over the
prompt's "commit the current output". The tag `bank-v0` is local; the remote has rejected tag pushes in this environment.
`main.py` has no `--input` flag (only `--sample`, `--out`), so the sample run used `--sample`.

## 0. Finding in one paragraph

The engines are sound; the agent is not agentic. At run time the model never parses a request, never chooses evidence and never reads
media. Parsing is regex plus a template registry (`scanner.scan`, called at `agent.py:120`). `compile_contract` (`compiler.py:24`) is
only called from `evaluation/live_eval.py:73` and tests, never from the agent. The only model calls in a normal run are the two
wording calls (`wording.py:36`, `:75`), each wrapped in `except Exception` and falling back to code text. Vision digests are built
offline into `digests.json` and only looked up (`digests.py:11-31`). A run works with no API key at all. That is the profile of a
hardcoded workflow with LLM calls, which is what the grader asks about.

## 1. Module map (today -> target stage)

| File (key lines) | Role today | Target stage |
|---|---|---|
| `main.py` (:21-46) | sequential loop; flags `--sample --out`; one `traces/scored.jsonl` with statuses only | orchestration: add flags, workers, checkpoint, per-case traces |
| `scanner.py` (`scan` :18), `adapter.py` (`adapt` :112, `route` :101), `templates.json` | regex + template contract | 1 PARSE (becomes the independent checkers) |
| `compiler.py` (:24) | model contract for residual clauses only; unused by the agent | 1 PARSE (becomes the primary reader) |
| `types.py` (`Clause` :20, `Fact` :28, `Claim` :38, `Allocation` :51, `Row` :62) | typed handoffs; no `Contract`, `EvidenceView` or `Findings` | all stages |
| `db.py` (`DB` :23) | in-memory SQLite, canonical row order | 2 LOAD |
| `evidence.py` (`resolve_outcome` :62, `resolve_secondary` :80, `resolve_limit` :93, `cells` :111) | cutoff, authority tiers, supersession, pending | 2 LOAD (tier engine stays) |
| `digests.py` + `digests.json`, `tools/build_digests.py` | offline vision digests; lookup only | 2 LOAD media -> `media.py` |
| `comparisons.py` (`analyzed` :127, `proposed` :211, `ad_element` :196), `creative.py` (:19-233) | rule-based comparisons, creative, peer, brief | 3 INVESTIGATE tools |
| `metrics.py` (:11, :26, :32), `calculators.py` (:8-67), `tolerance.py` | metric engine and calculators | 4 DECIDE (unchanged) |
| `agent.py` `_gate_reason` :69, `_net_gate` :84 | gate cascade inside agent.py | 4 DECIDE (extract to `gates.py`) |
| `planner.py` (`greedy` :32, `quoted_block` :50), `menu.py` (`solve_menu` :89), `blocks.py` | five planner modes | 4 DECIDE (unchanged) |
| `agent.py` (`solve` :108, `_solve` :119, `_scan_cells` :145 ... `_free_rationale` :308) | one pipeline holding every stage | split by stage |
| `claims.py` (`build_claims` :29), `renderer.py` (`render` :54), `blocks.py` (:47) | claim ledger, code-rendered text | 5 WRITE |
| `wording.py` (:34, :73) | model rewording with number/token checks | 5 WRITE (becomes the writer) |
| `writer.py` (`write_csv` :26), `types.py` (`validate_cell` :86), `schemas/` | per-cell schema validation, CSV | 6 CHECK |
| `llm.py` | cached JSON-schema calls, retries, usage log, budget check | runtime (harden) |
| `evaluation/` (`checks.py`, `asks.py`, `claims_check.py`, `metamorphic.py`, `judge.py`, `mutants.py`, `main.py`) | independent verifier and offline checks; imports nothing from `letscook/` (reads schemas and `digests.json` as data, `checks.py:16`, `:41`) | 6 CHECK offline |

## 2. Gap matrix (every element of the target: keep / refactor / add / remove)

| # | Target element | Today | Verdict | Where | Effort |
|---|---|---|---|---|---|
| 1 | Model parses every request into a typed `Contract` | `scan()` only | add (promote and widen `compiler.py`) | `agent.py:120`, `compiler.py:24` | 45 min |
| 2 | ADAPT + scanner as independent checkers; `parse_status`; one resolve call; `PARSE_CONFLICT_POLICY` | scanner is the contract; no per-field status, no resolve | refactor | `scanner.py:18`, `adapter.py:112` | in #1 |
| 3 | Every value appears in its quoted span; unknown scopes rejected | compiler only | keep, extend to all fields | `compiler.py:36` | in #1 |
| 4 | Tool registry is the only door to data; cutoff in the loaders | cutoff is in `Evidence`, but 18 direct `db.q` reads sit outside it (below) | add `tools.py`, route them | `agent.py:274,325`; `comparisons.py:51,65,105,107`; `creative.py:24,37,96,155,156,160,185,191,193,232,233`; `menu.py:91` | 35 min |
| 5 | Opened-records ledger per case | none; `scored.jsonl` has statuses only | add | `main.py:36-46` | in #4 |
| 6 | Media tool: vision on demand, ffmpeg frames, corrupt file -> `unread.csv` | offline digest lookup; no unread register | add `media.py` | `digests.py:11-31` | 30 min |
| 7 | Investigate loop, cap 8 steps, tools = engines, completeness guard | absent (no `investigate.py`, no `open_ask.py`) | add | n/a | 60 min |
| 8 | Claim binding on model findings | binding exists for wording only | extend | `wording.py:22,57`, `claims.py:29` | in #7 |
| 9 | Decide stage code-only; optimality check on every row | engines are code-only; optimality is offline only | refactor | `planner.py`, `agent.py:193`, `evaluation/checks.py` | 20 min |
| 10 | Model writes text from the ledger; number/id check; one retry then flag | model rewords code drafts; check exists; no retry, no flag; silent fallback | refactor | `wording.py:34-78` | 25 min |
| 11 | Run-time validator that refuses to write | schema check per cell; no refuse-to-write | refactor | `writer.py:26`, `types.py:86` | 15 min |
| 12 | Missing key stops the run | run completes without a key; `NoKey` swallowed | change | `llm.py:14`, `wording.py:37,76` | in S1 |
| 13 | Retry only 408/409/429/5xx, never quota | retries every exception, `2**attempt` backoff | refactor | `llm.py:87-91` | in S1 |
| 14 | Usage log with stage and case_id | model/tokens/cached/retries/latency only | extend | `llm.py:96` | in S1 |
| 15 | `COST_GUARD_USD` with projection | `LLM_BUDGET_USD` default 30, spent-so-far only | rename + project | `llm.py:38-42` | in S1 |
| 16 | `main.py` flags `--input --cases --limit --no-cache --shuffle --workers --offline`; checkpoint; per-case traces | only `--sample --out`; sequential | add | `main.py:21-25` | in S1 |
| 17 | `flags.csv`, `unread.csv` | absent | add | n/a | in S1/S3 |
| 18 | Typed handoffs `Contract / EvidenceView / Findings` | absent | add | `types.py` | in #1, #7 |
| 19 | Data never in a system prompt | holds for wording and compiler | keep; add injection test | `wording.py:36`, `compiler.py:33` | R5 |
| 20 | Evaluator independent of the agent | holds | keep | `checks.py:16,41` | 0 |
| 21 | `code/docs/` set; `CLAUDE.md` with the standing rules under `@AGENTS.md` | `code/docs/` and `CLAUDE.md` absent on main; `docs/CONTRACT.md` and `docs/STATUS.md` exist | add in R1 | repo root | R1 |

## 3. Decision audit

**Judgments code makes that the target gives the model** (all regex or template, with file):
reading the question (allocation mode, block/menu, min outcomes, max bookings, tolerance: `scanner.py:18-30`, `tolerance.py:18`,
`menu.py:28`); per-unit values, test price per arm, fees, deadline (`comparisons.py:183`, `agent.py:33`); which A/B comparison is
meant and whether arms pool (`comparisons.py:50-127`); peer comparability (`creative.py:151`); which creative detail to cite and the
element label (`creative.py:92`, `comparisons.py:196`); copy language against audience (`comparisons.py:92-114`); which asks exist
(`evaluation/asks.py`, `agent.py:261`).

**Model output used with no code check:** none in the agent today; wording checks numbers and tokens (`wording.py:22,57`). The compiler's
span check is the only other boundary and is unused. The new work is a check for each new model output (Contract, Findings, creative text).

**Evidence that model-first parsing needs guard rails** (`code/evaluation/live_eval.md`, Round 3): the live compiler returned constraints
for 3 of 38 requests, marked 36 of 38 hard-unresolved where the scanner marks 0, and returned a 12% cap as 0.12 where the scanner uses 12.
The Contract schema must fix units, require a quoted span per field, and keep "unresolved" narrow, or fail-closed zeroes most rows.

**Known weak outputs from the Round 3 audit and labelling that the target must fix:** slot-inventory test cost and deadline fields
missing (case_433); peer comparability reason says the window matches when definition and length differ (case_68); creative brief borrows no
peer detail (case_275); ties broken by ad ID although a signed placement note decides (case_570).

## 4. Risk audit

| Risk | Where | Effect |
|---|---|---|
| Output written with no model call | whole `_solve` path; `wording.py:37,76` catch every exception | a normal run succeeds with zero model calls; failures are invisible, not flagged |
| Swallowed exceptions / silent fallbacks | `agent.py:113` (any exception becomes a failed row, no flags file); `wording.py:37,76`; `llm.py:89` retries auth/quota errors too; `menu.py:51` (`KeyError`) | silent degradation |
| Reads that skip the tool layer | the 18 sites listed in gap 4 each apply `as_of` inline | one missed filter leaks future data; no ledger entry |
| NULL becoming 0 | `evidence.py:78` keeps `None` as pending; `metrics.py` handles `None`; no known path | looks safe; pin with a test (REQ in R1) |
| Peer ad or ineligible scope funded | `evidence.py:119` filters `ad_source='campaign'`; `agent.py:128` keeps `eligible` cells | safe today; must stay inside the new tool layer |
| Unbounded cost | no loop yet; guard is spent-so-far with default 30 USD (`llm.py:38-40`) | the loop must project cost before each call |
| Cost of the target | per case: parse ~2k tokens, investigate 4 to 8 steps with growing context (~25k-50k input), write ~4k: about 0.07-0.15 USD at 2/10 USD per 1M tokens, 35-75 USD for 500 cases (estimate, not measured) | one full run can exceed the 60 USD guard at 8 steps; about 89.8 USD of credit remain (spent about 10.2); reruns must use the cache |
| Nondeterminism | the sol models reject temperature 0 (`llm.py:1`, `:69`) | replay exact only through the cache; `--no-cache` runs differ |
| Regression of allocations | model-first parse can change `Contract` fields that the planner reads | gate: any allocation or unallocated diff against `bank-v0` is explained before the next step |

## 5. Reuse list (engines that become investigate tools, unchanged)

| Tool | Backed by |
|---|---|
| `get_case` | `DB` + `Evidence.cells` scope list (`evidence.py:111`) |
| `query_performance` | `resolve_outcome` :62, `resolve_secondary` :80 |
| `get_limits` | `resolve_limit` :93 |
| `get_comparison` | `comparisons.ab_tests_for` :50, `_arm_stats` :61, `_varied` :121 |
| `inspect_creative` | `creative.copy_recommendation` :92 + new `media.py` over `digests.py` |
| `video_segments` | `creative.video_recommendation` :19 |
| `calculate` | `calculators.py` :8-67, `tolerance.py`, `blocks.facts` |
| Decide | `planner.greedy/quoted_block`, `menu.solve_menu`, `metrics.*`, gates from `agent.py:69,84` |

## 6. Ordered step plan for R2 (windows: R2 05:45 to 10:00 = 255 min)

| Step | Work | Est. | Gate |
|---|---|---|---|
| S1 | `llm.py` retry classes, usage log (stage, case_id), missing-key stop, projected cost guard, `--offline`, `--workers`, `flags.csv`; `main.py` flags and per-case traces | 30 | pytest; sample unchanged |
| S2 | `tools.py` + opened-records ledger; route the 18 direct reads through it; one made-up-case test | 35 | allocation diff 0 vs `bank-v0` |
| S3 | `media.py`: vision schema, ffmpeg frames, digest cache by file hash, `unread.csv` | 30 | corrupt-file fixture |
| S4 | Parse: model-first `Contract`, scanner and ADAPT as checkers, resolve call, `parse_status`, policy switch; made-up-case test | 45 | parse_status counts; sample 37/37 |
| S5 | `investigate.py`: tool loop, claim binding, ledger filter, completeness guard, cap flag; made-up-case test | 60 | opened_by: code share; sample score |
| S6 | Decide: Findings into gates and planner; optimality check in the run; made-up-case test | 20 | allocation diff 0 |
| S7 | Write: model text from the ledger; number/id check; one retry then flag | 25 | claims checker green |
| S8 | Check: run-time validator, completeness, `evaluation/gate.py` | 15 | gate prints all lines |

Total 260 min against 255 available: five minutes over, so S3 is the first thing to shorten (cut rule 3 drops its reviewer pass). If the first
20 cases of S5 run above the projected cost, reduce the step cap before the full run and record it in `DECISIONS.md`.

## 7. What I need from you before R1/R2

1. **Cost.** An 8-step loop on all 500 cases is estimated at 35-75 USD of the 89.8 USD left. Accept a guard that projects cost per case and lowers the step cap if the first 20 cases run expensive?
2. **Allocation changes by design.** Model-first parse changes allocations wherever the model's Contract differs from the scanner's and the resolve call picks the model. Accept those only when the resolve call quotes a span, and list every such diff for review?
3. **Reviewer input.** Session R's `MODE: ANALYZE` report is not available to me; paste it and I will confirm or reject each point with file:line.
