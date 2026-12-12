# Let's Cook: "Are the Campaigns Working?" (HackerRank Orchestrate, December 2026)

For each request, recommend which ad variants to fund, in which scope, and how much, using only evidence available
by `as_of`. Code decides every number; no model is needed to reproduce `output.csv`.

## Setup

```bash
python3 -m pip install -r requirements.txt      # jsonschema, pytest, ruff, pillow; openai only if you enable it
```

Python 3.11+. `ffmpeg` and an OpenAI key are needed only to rebuild vision digests; reproducing `output.csv` needs neither.

## Reproduce `output.csv` (one command)

Run from this solution folder (the unzipped `code.zip`, or `code/` in the repository). The supplied `dataset/` folder
must sit next to the solution folder, or set `DATASET_ROOT` to the folder that contains `dataset/`:

```bash
python3 main.py                     # writes output.csv next to dataset/ (500 rows); --sample runs the 37 worked requests
```

Inside the repository checkout the same command is `python3 code/main.py`. Inputs in `dataset/` are never modified.
Scored traces (one JSON line per case) go to `traces/scored.jsonl`.

## Run the evaluator

```bash
python3 evaluation/main.py                            # one verdict per case_id -> evaluation/evaluation.md
python3 evaluation/metamorphic.py                     # evidence mutation invariants -> evaluation/metamorphic.md
python3 evaluation/mutants.py                         # verifier detection calibration -> evaluation/mutants.md
python3 tools/compare_samples.py output_sample.csv    # after `main.py --sample`: field diff vs worked plans
python3 -m pytest tests                               # unit + golden tests
```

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
   the limit check are reported, and the evidence level (descriptive / supported / isolated) is stated. Proposed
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
appended after the model's text. `tools/warm_wording.py` fills the replay cache in parallel; `tools/richness_gap.py`
measures the gap to the worked plans (`evaluation/richness_gap_before.md` and `_after.md`).

## Nondeterminism, cost and reproducibility

`python3 main.py` is deterministic. Models never produce a number: they only (1) described the media once into
`letscook/digests.json` and (2) reword the statistics sentence of creative reasons, and every rewording passes binding
checks (no new numbers, IDs and quotes kept, no causal words, no status upgrade) or falls back to the code template.
The models used (`OPENAI_MODEL_TEXT` = gpt-6.1-sol, `OPENAI_MODEL_VISION_JUDGE` = gpt-6.2-sol) reject temperature 0,
so exact replay comes from the content-addressed cache in `cache/` (shipped in `code.zip`): with the cache present a
run makes zero paid calls and, with or without a key, gives a byte-identical `output.csv`. Every call is logged to
`traces/llm_usage.jsonl`; `evaluation/usage_report.md` totals them (about $2.1 for the whole project at the confirmed standard rates of $2.00 in / $10.00 out per 1M tokens). A hard cap (`LLM_BUDGET_USD`, default $30) stops further calls.
Copy `config.example.env` to `.env` for local settings; never commit keys.

The AI judge (`evaluation/judge.py`, `ai_eval.md`) is decomposed: one yes/no check per call with the facts supplied
(ask coverage, number binding, status honesty, causal overreach) plus a pairwise usefulness check in both orders. The
first holistic judge failed calibration and was replaced. Only `causal_overreach` meets the trust thresholds; the other
checks stay advisory. Pairwise it still prefers the worked plans in 33 of 37 cases (ours 2, tie 2), so the deterministic
verifier stays primary and judge notes are advisory. Tests and the metamorphic suite run with `LETSCOOK_WORDING=0`, so they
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
- **Row order.** Output never depends on the physical row order of the dataset: tables are loaded in canonical order,
  every query has a total `ORDER BY`, and every output list is sorted (metamorphic invariant `shuffle_all_tables_reversed`).

## Known limits

See `SOLUTION.md` ("Deviations and open decisions").
