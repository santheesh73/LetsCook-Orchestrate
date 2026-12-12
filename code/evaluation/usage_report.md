# Usage report

Source: `code/traces/llm_usage.jsonl` (377 logged calls).
Prices: $10.0/M input, $40.0/M output. **Not confirmed: pessimistic placeholders, so the cost below is an upper bound.**

| model | calls | cache hits | tokens in | tokens out | retries | cost USD |
|---|---|---|---|---|---|---|
| gpt-6.1-sol | 33 | 17 | 2215 | 2085 | 0 | 0.1056 |
| gpt-6.2-sol | 344 | 25 | 445980 | 117674 | 0 | 9.1668 |

Total cost (upper bound): **$9.2723** of the $100 credit. Paid calls: 335. Cached replays: 42.
Average per scored request (500): $0.01854.

Phases: vision digests (88 assets, one call each), wording of creative reasons (cached), judge calibration and a 60-case scored run.
A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte.
