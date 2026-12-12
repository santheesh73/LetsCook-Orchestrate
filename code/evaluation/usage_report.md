# Usage report

Source: `code/traces/llm_usage.jsonl` (17122 logged calls).
Prices: $2.0/M input, $10.0/M output. Standard rates confirmed by the user. Cached-input discounts are not applied, so the cost is a slight upper bound.

| model | calls | cache hits | tokens in | tokens out | retries | cost USD |
|---|---|---|---|---|---|---|
| gpt-6.1-sol | 14187 | 12115 | 546997 | 272677 | 140 | 3.8208 |
| gpt-6.2-sol | 2935 | 846 | 1763771 | 247477 | 0 | 6.0023 |

Total cost (upper bound): **$9.8231** of the $100 credit. Paid calls: 4161. Cached replays: 12961.
Average per scored request (500): $0.01965.

Phases: vision digests (88 assets, one call each), creative-reason wording, whole-rationale wording (about 500 drafts, three prompt versions), judge calibration (one holistic and two decomposed versions) and 60-case scored runs. Logged calls also include cached replays from tests and reruns.
A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte.
