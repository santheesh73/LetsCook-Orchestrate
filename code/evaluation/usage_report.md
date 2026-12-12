# Usage report

Source: `code/traces/llm_usage.jsonl` (518 logged calls).
Prices: $2.0/M input, $10.0/M output. Standard rates confirmed by the user. Cached-input discounts are not applied, so the cost is a slight upper bound.

| model | calls | cache hits | tokens in | tokens out | retries | cost USD |
|---|---|---|---|---|---|---|
| gpt-6.1-sol | 174 | 158 | 2215 | 2085 | 0 | 0.0253 |
| gpt-6.2-sol | 344 | 25 | 445980 | 117674 | 0 | 2.0687 |

Total cost (upper bound): **$2.0940** of the $100 credit. Paid calls: 335. Cached replays: 183.
Average per scored request (500): $0.00419.

Phases: vision digests (88 assets, one call each), wording of creative reasons (cached), judge calibration and a 60-case scored run.
A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte.
