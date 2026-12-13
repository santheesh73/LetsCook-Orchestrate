# Let's Cook: design (written from the code as it is, 2026-12-12)

Entry: `python3 code/main.py` -> `output.csv`. Per case, `letscook/agent.py:107 Agent.solve` runs the stages below and never raises (failure -> `execution_status: failed`, budget left unallocated).

1. **Understand** (`adapter.py`, `scanner.py`, `compiler.py`): sentences are normalised and matched to `templates.json`; a regex scanner extracts rule families into a contract. `compiler.py` can send residual clauses to the model but was not needed on this data, so no number or rule comes from a model.
2. **Evidence** (`evidence.py`, `db.py`, `metrics.py`): SQLite read in memory with total ORDER BY. Outcome-report and ad-limit authority tiers; everything dated after `as_of` is ignored.
3. **Decide** (`gates.py`/`planner.py`, `blocks.py`, `menu.py`, `tolerance.py`): gate cascade, then greedy by cost per outcome, net-value, volume, quoted-block enumeration, menu enumeration, shared caps, worst-case cohorts. Budget identity enforced. Fail closed on unresolved hard rules.
4. **Enrich** (`comparisons.py`, `creative.py`, `digests.py`): analysed A/B tests, proposed tests (one varied element, held-fixed list, decision rule, cost and deadline arithmetic), creative recommendations with timestamps and quoted copy, peers, briefs, language match. 88 vision digests (`digests.json`) are cached model output.
5. **Express** (`claims.py`, `renderer.py`, `wording.py`): every sentence is rendered by code from claims. `gpt-6.1-sol` may shorten the rationale; the result is accepted only if it adds no number, keeps the key numbers, IDs and places, has no causal word and no status upgrade, else the code text is used.
6. **Write** (`writer.py`): schema-validated compact JSON, exact header, LF.

Model use (cached in `code/cache/`, logged in `code/traces/llm_usage.jsonl`, hard cap `LLM_BUDGET_USD`): vision digests and rationale rewording (`gpt-6.1-sol`), judge (`gpt-6.2-sol`). The sol models reject temperature 0, so exact replay comes from the cache, not the model.
Independent verifier: `code/evaluation/` imports nothing from `letscook/`.

Known limits: no model-driven tool loop (the pipeline is rule-based by design); five functions exceed 60 lines; test arms are generic ("creative element") in 111 rows; the top-100 templates are unreviewed by the participant; the cold-run noise floor of the wording layer is unmeasured.
