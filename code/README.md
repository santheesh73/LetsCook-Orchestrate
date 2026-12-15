# Let's Cook: "Are the Campaigns Working?" (HackerRank Orchestrate, December 2026)

For each of 500 requests, recommend which ad variants to fund, in which scope, and how much, using only evidence available by `as_of`.
**The model investigates, code proves**: a model reads each request, opens evidence through registered tools and words the answer;
code computes every number, applies every gate, plans the money and checks everything the model says.

| Stage | File | Who decides |
|---|---|---|
| PARSE | `parse.py` (+ `adapter.py`, `scanner.py` as independent checkers) | model reads the request into a contract; scanner and templates re-read it; a disagreement goes to one resolve call that must quote the request |
| LOAD | `tools.py`, `media.py` | code: the only door to data; cutoff inside every loader; opened-records ledger; corrupt media to `evaluation/unread.csv` |
| FIT | `fit.py` | when a question or a signed note states a requirement on the shipped creative, the model maps it to facets and judges each candidate with a quote; code checks every facet against the records (CTA, media kind, places, exact quotes) and a candidate that does not fit is not fundable (no fit: no spend). `LETSCOOK_FIT=off` disables it for tests |
| INVESTIGATE | `investigate.py` | model opens evidence (cap 8 steps); code drops findings that cite unopened ids, downgrades unsafe pooling and peer verdicts, and opens anything the decision needs but the model skipped |
| DECIDE | `evidence.py`, `metrics.py`, `planner.py`, `menu.py`, `optimality.py` | code only; an optimality certificate runs on every row |
| WRITE | `wording.py`, `claims.py`, `renderer.py` | model rewords code-rendered text; code checks numbers, quotes, statuses and record ids; one retry, then the code text is kept and the row flagged |
| CHECK | `writer.py` (run time), `evaluation/` (offline) | code: refuses to write a bad run |

The model/code boundary: a model never produces a number that reaches `output.csv`. Findings never move an allocation (`docs/EXCEPTIONS.md` EX-4).
The one model judgement that moves money is placement fit (FIT): it runs three times and the majority wins; a split where a minority says no ad fits books nothing (D-25, `evaluation/fit_repeatability.md`: 45 of 47 decisive rows agreed across three runs).

## Submission at a glance (final state)

| Item | Value | Source |
|---|---|---|
| `output.csv` | 500 rows, sha256 `6ad47d4f43bb07e364efc1ffd2996e42bd2b45f084155167185c590aeab49f27` | two replays and a clean-room unzip give the same bytes |
| Worked samples | allocations 37/37, unallocated 37/37, decision metrics 270/270 | `python3 main.py --sample` then `evaluation/score.py` |
| Independent verifier | 431 PASS, 69 WARN (model-judgement or documented-gap reason codes), 0 FAIL | `evaluation/evaluation.md` |
| AI judge (gpt-6.2-sol, all 537 rows) | after human adjudication, no real number, status or causal defect; pairwise vs worked plans: ours 3, worked 32, tie 2 | `evaluation/ai_eval_full.md` |
| Tests | 241 passed, ruff clean | `python3 -m pytest tests` |
| Spend | $44.56 of $100 logged (gpt-6.1-sol $40.90, gpt-6.2-sol $3.66); final no-cache run $17.01 | `evaluation/usage_report.md` (from `traces/llm_usage.jsonl`) |

## What is in `code.zip`

`main.py` (entry point), `letscook/` (the agent: one stage per module, prompts inline next to the call that uses them, `digests.json` media descriptions), `evaluation/` (independent verifier, AI judge, `evaluation.md`, `usage_report.md`), `tests/` (unit, golden and adversarial), `tools/`, `docs/`, `requirements.txt`, and the scored traces `traces/scored.jsonl` and `traces/sample.jsonl`. The tests replay 81 recorded model responses in `tests/fixtures/model_responses/` (336 KB), so `python3 -m pytest tests` runs from the unzipped folder with no key (240 passed, 1 skipped: the repository-layout check). Left out as SUBMISSION.md asks: the dataset, the model-response cache, per-run checkpoints and the raw call log.

## Setup

```bash
python3 -m pip install -r requirements.txt      # jsonschema, pytest, ruff, pillow, openai (openai is imported only for a call the replay cache does not hold)
```

Python 3.11+. Environment variable names (values are never stored in the repo): `OPENAI_API_KEY` (required by `main.py`; the run stops before row 1 without it),
`OPENAI_MODEL_TEXT` (gpt-6.1-sol), `OPENAI_MODEL_VISION_JUDGE` (gpt-6.2-sol), `PRICE_IN_PER_M`, `PRICE_OUT_PER_M`, `LLM_BUDGET_USD` (default 30), `COST_GUARD_USD` (default 60),
`PARSE_CONFLICT_POLICY` (`model_resolve` default or `template_wins`; the shipped output uses `template_wins`, see D-19), `LETSCOOK_BRIEF` (`1` puts the client brief into the investigate tool `get_case`; default off), `LETSCOOK_DELIMIT` (`1` wraps tool results and drafts in `<data>` tags; default off), `LETSCOOK_CACHE_DIR`, `DATASET_ROOT`, `MAX_RETRIES`, `PROMPT_VERSION`, `SCHEMA_VERSION`, `TEMPLATE_VERSION`. Test switches that skip a model stage: `LETSCOOK_PARSE=scanner`, `LETSCOOK_INVESTIGATE=off`, `LETSCOOK_WORDING=0`. `ffmpeg` is needed only to build vision digests for new media.

## Reproduce `output.csv` (one command)

Run from this solution folder (the unzipped `code.zip`, or `code/` in the repository). The supplied `dataset/` folder
must sit next to the solution folder, or set `DATASET_ROOT` to the folder that contains `dataset/`:

```bash
PARSE_CONFLICT_POLICY=template_wins OPENAI_API_KEY=<your key> python3 main.py   # writes output.csv next to dataset/ (500 rows); --sample runs the 37 worked requests
```

`code.zip` follows SUBMISSION.md and ships no cache, so a run from the zip makes real model calls: about $0.034 per request at $2.00 / $10.00 per 1M tokens (about $17 for all 500; `--limit 5` costs a few cents). The first run fills `cache/`; a second run then replays it with no paid call and the same bytes. Because the models reject temperature 0, a fresh run can word some rationales differently from the shipped `output.csv`; numbers, allocations and statuses are computed by code and do not depend on the model's wording.
`PARSE_CONFLICT_POLICY=template_wins` settles the few requests where the model's parse and the independent scanner disagree (3 of 500) in favour of the scanner. The shipped `output.csv` was produced this way (decision D-19: in a fresh no-cache run the default `model_resolve` let the model's reading win on one menu request, EX-10). The final `output.csv` has sha256 `6ad47d4f43bb07e364efc1ffd2996e42bd2b45f084155167185c590aeab49f27`; two replays in a row from the development cache gave the same bytes (the cache itself is not shipped).
Flags: `--input --cases --limit --no-cache --shuffle --workers N --offline` (`--offline` is for tests: it replays the cache, never writes the root `output.csv`).
Exit codes: 0 ok, 1 a row failed, 2 refused (missing key, or `--offline` aimed at the root output), 3 cost guard, 4 the run failed its own validation and nothing was written.

Inside the repository checkout the same command is `python3 code/main.py`. Inputs in `dataset/` are never modified.
Scored traces (one JSON line per case: parse readings, investigation findings, optimality result, opened-records ledger) go to `traces/scored.jsonl`;
`evaluation/flags.csv` lists rows where a model call failed or a cap was hit, with the reason; `evaluation/unread.csv` lists unreadable media.

## Run the evaluator

```bash
python3 evaluation/main.py                            # one verdict per case_id -> evaluation/evaluation.md
python3 evaluation/metamorphic.py                     # evidence mutation invariants -> evaluation/metamorphic.md
python3 evaluation/mutants.py                         # verifier detection calibration -> evaluation/mutants.md
python3 tools/compare_samples.py output_sample.csv    # after `main.py --sample`: field diff vs worked plans
python3 evaluation/gate.py                            # R3 gate lines from the run's own artifacts
python3 -m pytest tests                               # unit, golden and adversarial tests
```

The evaluator is built for the full 500-row output. After a partial run (`--limit 5`) it still runs: it reports a contract error for each missing case and gives a verdict for the rows that exist.

## How it works

1. **Evidence** (`evidence.py`): cutoff-aware. Outcome reports are chosen by authority (dashboard exports and
   placeholders excluded; signed/final/reconciled beat plain snapshots; latest within tier). Ad limits are chosen
   by tier and effective/reported dates; next-window and unapproved rows are ignored. Pending stays pending.
2. **Metrics and gates** (`metrics.py`, `agent.py`): cost per outcome, net value or confirmed outcomes per
   (ad, scope); secondary rate compared unrounded and inclusive at the limit. A cell is funded only if eligible,
   not $0-limited, confirmed, within the limit and (when requested) above the minimum outcomes.
3. **Planner** (`planner.py`, `menu.py`): greedy by unit cost for linear objectives (caps are laminar, so greedy is
   optimal); exhaustive enumeration for signed block bookings and for booking menus defined in the question.
4. **Comparisons** (`comparisons.py`): completed A/B tests available by `as_of` are pooled per arm, both metrics and
   the limit check are reported, and the evidence level (descriptive / supported / isolated) is stated. Single-element credit is verified from the arms' ads
   (copy, CTA, media file, and the playback window of the same file), never taken from the data's change note.
   The client brief (`Tools.brief`) bounds the request: a budget above its total fails closed and test money is capped by its testing allowance. Proposed
   tests vary one element, list what is held fixed, state the switch rule, and include cost, available budget,
   fit and shortfall when the request gives prices. `unallocated_budget_usd` never includes test costs.
5. **Creative** (`creative.py`): video openings are chosen from segment CTA clicks per 100 playbacks with exact
   timestamps; copy, image, peer and brief entries cite the exact line or asset. What a shot visually shows is not
   claimed beyond `letscook/digests.json`, built once from the 88 media files (`tools/build_digests.py`, vision model,
   one call per asset, cached by SHA-256). Video claims quote the digest frame at the segment start; the verifier
   checks the quote against the digest.
6. **Claims and writer** (`claims.py`, `renderer.py`, `writer.py`): the rationale is rendered from computed claims;
   JSON cells are schema-validated, compact, UTF-8, LF.

## How the evaluator reviews decisions

`evaluation/checks.py` shares no code with `letscook/`. It re-derives funded cells from raw SQLite reports
with its own authority logic and checks the budget identity, eligibility, scope caps, ad limits, citation existence
and dates, a greedy optimality certificate, comparison and creative claims, and that every number in a rationale
exists in the row or request. `claims_check.py` rejects causal/significance wording.

## Rich rationales (Round 2)

`renderer.render` builds the rationale from claims: the answer first ("Fund ad_16 in Seattle ($81)"), the spend and
confirmed outcomes behind each funded figure, the best runner-up that fails the limit, what a pending result would
change, and why money stays unallocated. Places come from `case_scopes`. `wording.refine_rationale` (gpt-6.1-sol) may then
shorten and smooth that text under binding checks: no new number, every key number kept (allocations, unallocated amount,
funded figures), every ad ID and place kept, no causal words, no status upgrade. If any check fails the code-rendered text
is used. Sentences about tests, shared caps, conditional tests, worst cases and block values are always code-rendered and
appended after the model's text. Two code-rendered sentences were added in the final wording round (REQ-W10, REQ-W11; money columns
byte-identical): rows that ask for a creative edit or a completed comparison open with a direct answer built from facts already in the row
(`lead.py`: the edit with its timestamp or quoted line and the measured reason, or each arm's result and the evidence level), and a row that books
nothing names each candidate's own reason instead of a generic sentence. Placement-fit reasons say what the requirement asks for and what the
checked ad lacks (REQ-PF6). `tools/warm_wording.py` fills the replay cache in parallel; `tools/richness_gap.py`
measures the gap to the worked plans (`evaluation/richness_gap_before.md` and `_after.md`).

## Nondeterminism, cost and reproducibility

Models never produce a number. They read requests (parse), choose which evidence to open (investigate), describe media once into
`letscook/digests.json`, and reword code-rendered text (write); every rewording passes binding checks (no new numbers, record ids
must come from the claim ledger or the opened-records ledger, quotes kept, no causal words, no status upgrade) or falls back to the code text.
Data never enters a system prompt, and the parse prompt delimits the request as untrusted `<request>` data; the investigate and write prompts can delimit tool results and drafts too (`LETSCOOK_DELIMIT=1`, built and tested, off by default because it changes every prompt and so the banked cache; EX-7).
The models used (`OPENAI_MODEL_TEXT` = gpt-6.1-sol, `OPENAI_MODEL_VISION_JUDGE` = gpt-6.2-sol) reject temperature 0,
so exact replay comes from the content-addressed cache in `cache/`, which a run creates (it is not shipped in `code.zip`): with the cache present a
run makes zero paid calls and gives a byte-identical `output.csv`. Every call is logged to
`traces/llm_usage.jsonl` (created by a run; the development log is summarised in the report, not shipped); `evaluation/usage_report.md` totals them per stage at the confirmed standard rates of $2.00 in / $10.00 out per 1M tokens.
A hard cap (`LLM_BUDGET_USD`) stops further calls and `COST_GUARD_USD` stops a run whose projected cost passes it.

**Final run (measured, run).** Sources: `evaluation/usage_report.md`, `evaluation/hybrid_proof.md`, `traces/llm_usage.jsonl`. The run
`python3 code/main.py --no-cache --workers 6` on all 500 requests logged 4,958 calls (4,949 paid): parse 504, investigate 3,880, write 574;
5,135,208 input and 674,150 output tokens (11,619 per request); $17.01 at $2.00 / $10.00 per 1M tokens ($0.034 per request); wall time
3,549 s (59.1 min, 6 workers). Every case had a parse call and an investigate call; parse_status was agreed 495, resolved 3, model_only 2
(99.0% agreement of the model's parse with the scanner and ADAPT). The investigate loop took 4 to 8 steps (407 cases used 8; 5 hit the cap and
are flagged in `evaluation/flags.csv`); 704 of 5,578 cited records (12.6%) were opened only by code; no cited id is outside the opened-records
ledger. The cost guard ended that process with exit 3 after every case had been written (EX-9), and the run was resumed from its
checkpoints with no paid call. The shipped `output.csv` is the byte-identical replay of the responses this run recorded (D-19); a replay can
differ from the run's own text on rows where two cases share an identical prompt, because the later live answer overwrites the earlier one in
the cache (2 rows, wording only). Allocations, unallocated amounts and decision metrics did not change.
Copy `config.example.env` to `.env` for local settings; never commit keys.

The AI judge (`evaluation/judge.py`, `ai_eval.md`) is decomposed: one yes/no check per call with the facts supplied
(ask coverage, number binding, status honesty, causal overreach) plus a pairwise usefulness check in both orders. The
first holistic judge failed calibration and was replaced. Only `causal_overreach` meets the trust thresholds; the other
checks stay advisory. The final run (`evaluation/ai_eval_run.py both`) covered all 37 samples and all 500 scored rows: raw
32/37 and 485/500 clean; every flag was read by hand and found to be a false alarm (mostly block prices and computed test costs that the
judge's fact list lacks), recorded in `evaluation/ai_eval_full.md`. Pairwise it still prefers the worked plans in 32 of 37 cases (ours 3,
tie 2), so the deterministic verifier stays primary and judge notes are advisory. Tests and the metamorphic suite run with `LETSCOOK_WORDING=0`, so they
never call or pay for a model.

## Decisions

- **Uncapped cells.** An eligible (ad, scope) cell with no scope cap and no `ad_limits` row is bounded only by the
  request budget. This was verified on the data: 58 such cells in 44 scored cases (30 pass the gates, in 22 cases);
  none has any `ad_limits` row, and their questions treat the budget as the bound (for example "Which creative earns
  the next $145"). The trace records each one with the reason `no cap recorded; bounded by budget`
  (`traces/scored.jsonl`, field `cap_notes`). Signed block bookings are different: without a quoted block price a cell
  cannot be booked.
- **case_59 ad_102.** The kickoff's +31.75 was wrong. floor(135 x 220 / 1,024.2) = floor(28.998) = 28, so
  28 x ($6.30 - $0.55) - $135 = +$26.00. The decision (ad_101 at +$46.65) is unchanged.
- **Shared caps (authorized allocation change).** A question that says "the shared cap covers ad_A and ad_B together
  ... is $N" is a portfolio cap over those ads, effective from the latest amount dated on or before `as_of`. The
  planner fills best cells first and stops at the group's remaining room. Applying it changed exactly 9 scored cases
  (82, 207, 221, 332, 333, 375, 392, 416, 523): the second ad shrinks and $15 becomes unallocated. The verifier checks
  the group sum independently.
- **Conditional follow-up test.** "Recommend a follow-up creative test for ad_X only if the current cohort has a
  settled count of zero": the cohort is ad_X in the case's eligible scopes (ineligible scopes are evidence only).
  Met (every delivery confirmed, sum 0) gives exactly one proposed test on ad_X; pending or non-zero gives none and the
  rationale says why (10 cases met, 10 not met).
- **Completed tests are cited (D-20).** A row that analyzes a completed A/B test lists that test's id in `evidence_refs_json` (as the worked plans do), not only in `comparisons_json`. Found by the final hand check on 72 rows; fixed after the freeze with the user's approval; allocations, unallocated amounts and metrics did not change.
- **Row order.** Output never depends on the physical row order of the dataset: tables are loaded in canonical order,
  every query has a total `ORDER BY`, and every output list is sorted (metamorphic invariant `shuffle_all_tables_reversed`).

## Known limits

See `docs/EXCEPTIONS.md` (EX-1 to EX-12) and `SOLUTION.md` ("Deviations and open decisions"). Still open:
- Investigate findings are advisory and do not gate funding (EX-4); 5 rows hit the 8-step cap (EX-6, flagged).
- Placement fit rests on model judgement on 63 rows (47 decisive). The three-run vote makes it repeatable but books nothing on case_61 and
  case_581, where one run disagreed; case_75 books nothing where ad_54 is expected (EX-5, EX-11).
- Delimited tool results in the investigate and write prompts are built but off (EX-7), because switching them on changes every prompt and the
  replay cache.
- The worked plans remain more useful to a reader than ours on most samples (pairwise 3 / 32 / 2).
Fixed and shipped: the cost guard projecting in-flight spend (EX-9) and a booking reading with no count (EX-10).
