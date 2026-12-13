# Hybrid proof (final run)

Source: `code/traces/llm_usage.jsonl` rows 85383 to 90340 (4958 rows: the paid no-cache run), `code/traces/scored.jsonl` (500 traces), `output.csv`.

## 1. Model calls per stage

| stage | calls | cases with a call | cached |
|---|---|---|---|
| investigate | 3880 | 500 | 8 |
| parse | 504 | 500 | 1 |
| write | 574 | 479 | 0 |

- Cases with no parse call: []. Cases with no investigate call: [].
- Cases with a second parse-stage call (the resolve call on a disagreement, or a recompute): ['case_122', 'case_293', 'case_592'].
- Media: 0 calls in this run. The 88 vision digests are a one-time artifact keyed by file hash (`code/cache/`, built before the run) and are read from disk; `--no-cache` does not rebuild them.

## 2. Parse status and ADAPT

- parse_status over 500 rows: {'agreed': 495, 'model_only': 2, 'resolved': 3}; agreement (status `agreed`): 99.0%.
- fields the model filled, by whether a known template family was present (ADAPT): {('booking', 'adapt=False'): 2, ('booking', 'adapt=None'): 478, ('booking', 'adapt=True'): 20, ('conditional_test', 'adapt=None'): 20, ('contribution', 'adapt=None'): 10, ('min_confirmed', 'adapt=False'): 2, ('min_confirmed', 'adapt=True'): 40, ('per_ad_value', 'adapt=None'): 6, ('shared_cap', 'adapt=None'): 18, ('test', 'adapt=True'): 12}.
  - case_293: resolved [('booking', 'resolved', 'template_wins', None)]
  - case_490: resolved [('test', 'resolved', 'template_wins', None)]
  - case_592: resolved [('test', 'resolved', 'template_wins', None)]

## 3. Investigate loop

- steps per case: {4: 2, 5: 3, 6: 23, 7: 65, 8: 407}; cap hits: 5 ['case_237', 'case_246', 'case_268', 'case_426', 'case_454'].
- findings kept: 1685; dropped for citing an unopened id: 14.
- cited records opened only by code (completeness guard / evidence engine): 704/5578 (12.6%).

Example of a model decision that shaped a row: case_41, the model opened ['scope_141', 'delivery_545', 'outcome-report_1146'] and judged the peer ad not a fair benchmark: "Ad_23 is not an established fair benchmark. Its scope shares the GB poster-proximity audience label, but matching goal, placement and delivery window are not established by the opened records. A shared reporting date does not establish a shared delivery window, and its outcome definition is also mis". Code accepted it after its own goal/audience/window check; the creative entry in `output.csv` is worded as context only.

## 4. Citation check (ledger)

- cited ids not in the opened-records ledger: 0. Record ids named in the text but not in the ledger: 0.
- Each row also cites its own request id (500 rows): that is the input row, not a tool read, so it is not in the ledger by design.
- Numbers in text with no ledger fact: see the verifier's claims check (`code/evaluation/claims_check.py`, run inside `evaluation/main.py`); its result is the PASS count in `evaluation/evaluation.md`.
