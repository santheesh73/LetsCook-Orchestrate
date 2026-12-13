# Usage report (final run only)

Source of every number below: `code/traces/llm_usage.jsonl`, the 4958 rows from row 85383 to row 90340 (the rows logged by this run). Tokens and retries are as logged by `code/letscook/llm.py`; cost = tokens x the rates below (cached-input discounts are not applied, so the cost is a slight upper bound).

## Run

- Provider: OpenAI (strict JSON-schema calls; keys come from the environment, never logged).
- Models (config `code/config.example.env`): gpt-6.1-sol for the final run; project-wide split (gpt-6.1-sol and gpt-6.2-sol) is in the section "Project total by model" below.
- Rates (borrowed: confirmed by the user): $2.00 per 1M input tokens, $10.00 per 1M output tokens.
- Scored requests: 500; distinct case ids in this run's log rows: 500.
- Command: `python3 code/main.py --no-cache --workers 6` (the launch command recorded in `log.txt`).
- Start / end (UTC): 2026-12-13T04:20:54Z / 2026-12-13T05:26:49Z; wall time: 3549 s (59.1 min) (source: the run's own exit line).

## Totals

- Calls: 4958 (4949 paid, 9 cache hits). Retries: 69.
- Input tokens: 5135208. Output tokens: 674150. Total tokens: 5809358.
- Average tokens per request: 11619 (10270 in, 1348 out), over 500 requests.
- Estimated total cost: **$17.0119**; cost per request: $0.03402. Sum of the per-call `cost_usd` logged by the run: $17.0119.
- Call latency (paid calls, seconds, source `latency` field): median 2.8, p95 8.9, max 24.3.
- Cached-input tokens, time spent in ffmpeg and time spent in the database: not measured (not logged).

## Per model

| model | calls | cache hits | tokens in | tokens out | total tokens | retries | cost USD |
|---|---|---|---|---|---|---|---|
| gpt-6.1-sol | 4958 | 9 | 5135208 | 674150 | 5809358 | 69 | $17.0119 |
| **total** | 4958 | 9 | 5135208 | 674150 | 5809358 | 69 | $17.0119 |

## Per stage and model

| stage / model | calls | cache hits | tokens in | tokens out | total tokens | retries | cost USD |
|---|---|---|---|---|---|---|---|
| investigate / gpt-6.1-sol | 3880 | 8 | 4630042 | 508634 | 5138676 | 36 | $14.3464 |
| parse / gpt-6.1-sol | 504 | 1 | 352503 | 84461 | 436964 | 0 | $1.5496 |
| write / gpt-6.1-sol | 574 | 0 | 152663 | 81055 | 233718 | 33 | $1.1159 |
| **total** | 4958 | 9 | 5135208 | 674150 | 5809358 | 69 | $17.0119 |

Stages: `parse` (model-first contract), `resolve` (disagreement call), `investigate` (tool loop), `write` (wording of the text), `unstaged` (calls made outside a case, e.g. vision digests). A stage that does not appear made no call in this run.

## How this run was assembled

- Solve: 500 cases live with `--no-cache --workers 6` from 04:20:54Z to 05:20:03Z (3549 s); 4,949 paid calls, 0 cache hits. The process then exited 3 (the cost guard projected $65.87 from in-flight calls, a false positive; actual spend of this run was about $17; EX-9); all 500 checkpoints had been written.
- 05:23:32Z: resume from the 500 checkpoints, 0 model calls (verifier 499 PASS, 1 FAIL: case_293, EX-10). 05:26:49Z: case_293 recomputed with PARSE_CONFLICT_POLICY=template_wins, 9 logged calls (cached replays of this run own responses), verifier 500 PASS; output sha256 08ec7d14.
- Rows after this window are not counted above: after the hand check added the ab-test citation (D-20) the 500 cases were replayed from the cache of this run with 0 paid calls (three full replays, rows 90,721 onward, all cached), plus one sample run of 37 requests with 71 paid calls, $0.2979 (rows 90,341 to 90,720). Project spend to date: $30.00 before this run + $17.01 + $0.30 = about $47.31 of the $100 credit.
- The previous output.csv (sha256 29d29b55..., before the placement-fit fix below) is the byte-identical replay of the cached responses recorded by this run, produced with PARSE_CONFLICT_POLICY=template_wins (D-19); two replays in a row gave the same bytes. A replay and this run differ only in wording on rows where two cases share an identical prompt (the later live answer overwrites the earlier in the cache); allocations, unallocated amounts and metrics are identical.

## Placement-fit stage (added after the freeze; measured, run, from `traces/llm_usage.jsonl`)

- Stage `fit` (decision D-21): 376 paid calls to `gpt-6.1-sol` (526,679 input and 158,556 output tokens, $2.64 at $2.00 / $10.00 per 1M) while the stage was developed and tuned on the 74 rows that carry a requirement, plus 790 cache hits in later replays (1,166 logged `fit` calls in all).
- Rows other than those 74 make no `fit` call. Write-stage calls for the 32 rows that changed are in the per-stage totals above only if they were paid; the final output.csv (sha256 `6afd0a1a...`) is a byte-identical replay of the cache (two full runs in a row).
- Project total, every row of `code/traces/llm_usage.jsonl` (development runs, the final run, fit, wording, judge, vision digests; nothing beyond the file is estimated): **$43.30** ($1.09 of it is the last improvement round: the placement-fit repeatability runs and the cold parse check). The final no-cache run above is $17.01 of it.

## Project total by model (all logged calls; source: `code/traces/llm_usage.jsonl`, rates $2.00 in / $10.00 out per 1M)

| model | logged rows | paid calls (not cached) | cost USD | used for |
|---|---|---|---|---|
| gpt-6.1-sol | 169,914 | 13,066 | $40.89 | parse, investigate, fit, write (investigate $31.34, parse $4.29, fit $3.68, write $1.57) |
| gpt-6.2-sol | 7,259 | 4,682 | $2.41 | calls logged without a stage: the AI judge and the vision digests |
| **total** | 177,173 | 17,748 | **$43.30** | |

The final-run table at the top of this report lists only gpt-6.1-sol because the final no-cache run made no gpt-6.2-sol calls; the judge (gpt-6.2-sol, scoring only) ran on the finished output.
