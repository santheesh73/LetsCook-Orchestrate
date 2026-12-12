# Reconstruction analysis (R0): Let's Cook today vs the "model investigates, code proves" target

Read-only analysis of `code/letscook/` at tag `bank-v0` (commit `2ae09fd`). Line numbers are for that commit.
Baseline: pytest 64 pass; `main.py --sample` 37/37 allocations, 37/37 unallocated, 270/270 metric entries;
`output.csv` md5 `2470a543da5df010062774c31532877c` (copy in untracked `banked/bank-v0/`, because AGENTS.md keeps generated
submission files out of git); verifier 500 PASS; per-column scores saved in `code/evaluation/baselines/bank-v0.json`.

## 0. The one-paragraph finding

The engines are sound. The agent is not agentic: at run time the model never parses a request, never chooses evidence and never
reads media. Parsing is regex plus a template registry (`scanner.scan`, `agent.py:120`). `compile_contract` exists
(`compiler.py:24`) but the agent never calls it; only `evaluation/live_eval.py:73` does. The only model calls in a normal run are two
wording calls (`wording.refine` `wording.py:34`, `refine_rationale` `wording.py:73`), both falling back to code text on any
exception. Vision digests are built offline into `digests.json` and only read at run time (`digests.py:11-31`). The run also works with
no API key. That is exactly the "hardcoded workflow with LLM calls" the grader looks for.

## 1. Module map (today -> target stage)

| File (lines) | Role today | Target stage |
|---|---|---|
| `main.py` (1-60) | sequential loop, flags `--sample --out` only, one `traces/scored.jsonl` (status + allocations) | orchestration; needs flags, workers, per-case traces, checkpoint |
| `scanner.py` (`scan` :18), `adapter.py` (`adapt` :112, `route` :101), `templates.json` | regex + template contract | 1 PARSE (checkers) |
| `compiler.py` (:24) | model contract for residual clauses; unused by agent | 1 PARSE (becomes the primary reader) |
| `types.py` (`Clause` :20, `Fact` :28, `Claim` :38, `Allocation` :51, `Row` :62) | typed handoffs; no Contract, EvidenceView or Findings types | all stages |
| `db.py` (`DB` :23) | in-memory SQLite, canonical row order | 2 LOAD |
| `evidence.py` (`resolve_outcome` :62, `resolve_secondary` :80, `resolve_limit` :93, `cells` :111) | cutoff, authority tiers, supersession, pending | 2 LOAD (tier engine stays) |
| `digests.py` + `digests.json`, `tools/build_digests.py` | offline vision digests, lookup only | 2 LOAD media (`media.py`) |
| `comparisons.py` (`analyzed` :127, `proposed` :211, `ad_element` :196), `creative.py` (:19-229) | rule-based comparisons, creative, peers, briefs | 3 INVESTIGATE tools |
| `metrics.py` (:11, :26, :32), `calculators.py` (:8-67), `tolerance.py` | metric engine, calculators | 4 DECIDE (unchanged) |
| `agent.py` `_gate_reason` :69, `_net_gate` :84 | gate cascade lives inside agent.py | 4 DECIDE (extract to `gates.py`) |
| `planner.py` (`greedy` :32, `quoted_block` :50), `menu.py` (`solve_menu` :89), `blocks.py` | five planner modes | 4 DECIDE (unchanged) |
| `agent.py` (`solve` :108, `_solve` :119 ... `_free_rationale` :308) | one pipeline, all stages | split by stage |
| `claims.py` (`build_claims` :29), `renderer.py` (`render` :54), `blocks.py:47` | claim ledger, code-rendered text | 5 WRITE |
| `wording.py` (:34, :73) | model rewording with number/token checks | 5 WRITE (becomes the writer) |
| `writer.py` (`write_csv` :26), `types.py:86 validate_cell`, `schemas/` | schema validation, CSV | 6 CHECK |
| `evaluation/` (`checks.py`, `asks.py`, `claims_check.py`, `metamorphic.py`, `judge.py`, `mutants.py`, `main.py`, `score.py` new) | independent verifier + offline checks | 6 CHECK offline |

## 2. Gap matrix (target element -> verdict)

| # | Target element | Today | Verdict | Where | Effort |
|---|---|---|---|---|---|
| 1 | Model parses every request into a typed `Contract` | not done; `scan()` only | add (promote `compiler.py`, widen schema) | `agent.py:120`, `compiler.py:24` | 45 min |
| 2 | ADAPT + scanner as independent checkers, `parse_status`, resolve call, `PARSE_CONFLICT_POLICY` | partial: scanner is the contract; no status per field, no resolve | refactor | `scanner.py:18`, `adapter.py:112` | in #1 |
| 3 | Span check (value appears in quoted span) | compiler only (`compiler.py:36`) | keep, extend to all fields | `compiler.py:35` | in #1 |
| 4 | Tool registry as the only door to data; cutoff in loaders | cutoff is inside `Evidence`; but `comparisons.py:53`, `creative.py:26` and `menu.py:70` query the DB directly | add `tools.py`, route those through it | `evidence.py`, `comparisons.py`, `creative.py`, `menu.py` | 35 min |
| 5 | Opened-records ledger per case | none; `scored.jsonl` has only statuses | add | `main.py:36-46` | in #4 |
| 6 | Media tool: vision on demand, ffmpeg frames, corrupt -> `unread.csv` | offline digest lookup only; no unread register | add `media.py` | `digests.py:11-31` | 30 min |
| 7 | Investigate loop, 8 steps, tools = engines, completeness guard | absent (no `investigate.py`; `open_ask.py` was never built) | add | n/a | 60 min |
| 8 | Claim binding on model findings | binding exists for wording only (`wording.py:22`, `:57`) | extend to findings | `claims.py:29` | in #7 |
| 9 | Decide stage code-only, optimality check on every row | engines are code-only; optimality is offline only (`evaluation/checks.py`) | refactor: run the check inside the run | `planner.py`, `agent.py:193` | 20 min |
| 10 | Model writes text from the claim ledger; number and id check; one retry then flag | model rewords code drafts; check exists; no retry, no flag, silent fallback | refactor | `wording.py:34-78` | 25 min |
| 11 | Run-time validator + refuse to write | schema validation per cell; no refuse-to-write gate | refactor | `writer.py:26`, `types.py:86` | 15 min |
| 12 | Failure rules: missing key stops the run | run completes without a key; `NoKey` is swallowed | change | `llm.py:14`, `wording.py:37`, `:76` | 25 min (S1) |
| 13 | `llm.py`: retry only 408/409/429/5xx, never quota errors | retries every exception with `2**attempt` backoff | refactor | `llm.py:87-91` | in S1 |
| 14 | Usage log per call with stage, case_id | log has model/tokens/cached/retries/latency only | extend | `llm.py:96` | in S1 |
| 15 | `COST_GUARD_USD`, projected | `LLM_BUDGET_USD` default 30, spent-so-far check (`llm.py:38-42`) | rename + project | `llm.py:38` | in S1 |
| 16 | `main.py` flags `--input --cases --limit --no-cache --shuffle --workers --offline`, checkpoint, per-case traces | only `--sample --out`; sequential; no checkpoint | add | `main.py:21-25` | in S1 |
| 17 | `flags.csv`, `unread.csv` | absent | add | n/a | in S1/S3 |
| 18 | Typed handoffs `Contract / EvidenceView / Findings` | `Clause/Fact/Claim/Allocation/Row` only | add | `types.py` | in #1, #7 |
| 19 | Data never in a system prompt | holds for wording/compiler (data goes in `user`) | keep, add injection test | `wording.py:36`, `compiler.py:33` | R5 |
| 20 | Evaluator independent of the agent | holds: reads schemas and `digests.json` as data only (`checks.py:16`, `:41`) | keep | n/a | 0 |
| 21 | Docs: CONTRACT, REQUIREMENTS, ARCHITECTURE, INTERVIEW in `code/docs/` | `docs/CONTRACT.md`, `docs/INTERVIEW_PREP.md` exist at repo root, not under `code/` | refactor in R1 | `docs/` | R1 |
| 22 | `CLAUDE.md` with the standing rules under `@AGENTS.md` | missing | add in R1 | repo root | R1 |

## 3. Decision audit

**Judgments code makes today that the target gives to the model** (each is a regex or template, with the file):
- Reading the question: allocation mode, block/menu detection, min outcomes, max bookings, tolerance (`scanner.py:18-30`, `tolerance.py:18`, `menu.py:28`).
- Per-unit values, test price per arm and fees, deadline (`comparisons.py:183 price_terms`, `agent.py:33 _contribution`).
- Which A/B comparison the question means, and whether arms can be pooled (`comparisons.py:50-127`).
- Peer comparability: goal, audience and window rules (`creative.py:151`).
- Which creative detail to cite, and the element label (`creative.py:92`, `comparisons.py:196`).
- Language match between copy and audience (`comparisons.py:92-114`).
- Which pending cell to mention (`renderer.py`, fixed in Round 3).
- Which asks exist (`evaluation/asks.py` families, `agent.py` conditional `:261`).

**Places model output is used with no code check:** none today for numbers (wording checks numbers and ids, `wording.py:22,57`). The compiler span check is the only other model boundary and it is unused in the agent. In the target, every new model output (Contract, Findings, creative text) needs its own check; that is the main new work.

**Live evidence that model-first parsing is risky** (`code/evaluation/live_eval.md`): when the live compiler read the 50 residual rule clauses it returned constraints for 3 of 38 requests, marked 36 of 38 hard-unresolved where the scanner marks 0, and returned a 12% cap as 0.12 where the scanner uses 12. So the Contract schema must fix units, require a quoted span per field, and treat "unresolved" as a narrow, justified status; otherwise fail-closed would zero out most rows.

## 4. Risk audit

| Risk | Where | Effect |
|---|---|---|
| Output with no model call | whole `_solve` path; `wording.py:37`, `:76` catch every exception | a normal run succeeds with zero model calls; failures are invisible, not flagged |
| Swallowed exceptions | `agent.py:113` (any exception -> failed row, no flags file); `wording.py:37,76` (silent fallback); `llm.py:89` (retries quota/auth errors too); `menu.py:51` (`KeyError`) | silent degradation; no `flags.csv` |
| Reads that skip the tool layer | `comparisons.py:53`, `creative.py:26`, `menu.py:70,122` query the DB directly (cutoff applied inline each time) | a missed `as_of` filter in any one query leaks future data; no ledger entry |
| NULL becoming 0 | `evidence.py:78` keeps `None` as pending; `metrics.py` handles `None`; no known path | looks safe; add a test that pins it |
| Peer or ineligible scope funded | `evidence.py:119` filters `ad_source='campaign'` and `eligible` in `_solve` (`agent.py:128`) | safe today; must stay inside the new tool layer |
| Unbounded cost | no loop yet; guard is spent-so-far with a 30 USD default (`llm.py:38`) | the new loop must project cost before each call |
| Cost of the target | est. per case: parse ~2k tokens, investigate 4 to 8 steps with a growing context (~25k to 50k input), write ~4k, so about 0.07 to 0.15 USD per case at 2/10 USD per 1M tokens, 35 to 75 USD for 500 cases | one full run may exceed the proposed 60 USD guard at 8 steps; about 89.8 USD of credit remains (spent 10.23); reruns must use the cache, and the guard must project |
| Nondeterminism | models reject temperature 0 (`llm.py:1`, `:69`) | replay is exact only through the cache; `--no-cache` runs will differ |
| Regression of allocations | model-first parse can change `Contract` fields that the planner reads | gate: any allocation or unallocated diff against `bank-v0` must be explained before the next step |

## 5. Reuse list (engines that become investigate tools, unchanged)

| Tool | Backed by |
|---|---|
| `get_case` | `DB` + `Evidence.cells` scope list (`evidence.py:111`) |
| `query_performance` | `resolve_outcome` :62, `resolve_secondary` :80 |
| `get_limits` | `resolve_limit` :93 |
| `get_comparison` | `comparisons.ab_tests_for` :50, `_arm_stats` :61, `_varied` :121 |
| `inspect_creative` | `creative.copy_recommendation` :92 plus new `media.py` over `digests.py` |
| `video_segments` | `creative.video_recommendation` :19 |
| `calculate` | `calculators.py` :8-67, `tolerance.py`, `blocks.facts` |
| Decide stage | `planner.greedy/quoted_block`, `menu.solve_menu`, `metrics.*`, gates from `agent.py:69,84` |

## 6. Ordered step plan for R2 (255 min available, no slack)

| Step | Work | Est. | Gate |
|---|---|---|---|
| S1 | `llm.py` retry classes, usage log fields (stage, case_id), missing-key stop, projected cost guard, `--offline`, `--workers`, flags.csv; `main.py` flags and per-case traces | 30 | pytest; sample unchanged |
| S2 | `tools.py` + opened-records ledger; route `comparisons`, `creative`, `menu` reads through it | 35 | allocation diff 0 vs `bank-v0` |
| S3 | `media.py`: vision schema, ffmpeg frames, digest cache by file hash, `unread.csv` | 30 | corrupt-file fixture |
| S4 | Parse: model-first `Contract`, scanner and ADAPT as checkers, resolve call, `parse_status`, policy switch | 45 | parse_status counts; sample 37/37 |
| S5 | `investigate.py`: tool loop, claim binding, ledger filter, completeness guard, cap flag | 60 | opened_by: code share; sample score |
| S6 | Decide: Findings into gates and planner; optimality check in the run | 20 | allocation diff 0 |
| S7 | Write: model text from ledger, number/id check, one retry then flag | 25 | claims checker green |
| S8 | Check: run-time validator, completeness, `evaluation/gate.py` | 15 | gate prints all lines |

Cost note for S5: cap the loop at 8 steps but record the average steps used; if the measured cost per case exceeds the projected guard, reduce the cap before the full run, and say so in `DECISIONS.md`.

## 7. Decisions this analysis needs from you before R1/R2

1. **Cost vs cap.** The 8-step loop on all 500 cases may cost 35 to 75 USD. With about 89.8 USD of credit left, a 60 USD guard allows one full run and almost no reruns. Do you accept a guard that projects cost per case, and a lower step cap if the first 20 cases run expensive?
2. **Model-first parse changes allocations by design.** The gate "no allocation change vs `bank-v0`" will fail wherever the model's Contract differs from the scanner's and the resolve call picks the model. Should such rows be accepted only when the resolve call quotes a span, with every diff listed for your review?
3. **Docs location.** The prompt says `code/docs/`; the existing contract and interview prep are in `docs/`. I plan to move them to `code/docs/` in R1 and keep a stub at the old path. OK?
4. **CLAUDE.md** does not exist; R1 adds it with the standing rules under an `@AGENTS.md` import.
