# Token usage and cost (final full run that produced output.csv)

Requests in the run: 500

Model providers used by the agent: **none**. This run made **0 model calls**: every number and sentence in `output.csv` is produced by deterministic code (regex scanner, SQLite evidence engine, planner, renderer).

| metric | value |
|---|---|
| model calls | 0 |
| input tokens | 0 |
| output tokens | 0 |
| total tokens | 0 |
| average tokens per request | 0 |
| estimated total cost | $0.00 |
| estimated cost per request | $0.00 |

The optional OpenAI compiler (`proofplan/compiler.py`) and vision digests are implemented as an adapter with caching and logging but were not enabled for this run (no API key configured). If enabled, this file is regenerated from `code/traces/llm_usage.jsonl`.

Development of the solution used a coding assistant (Claude Code); that usage is outside this run and is not included here.
