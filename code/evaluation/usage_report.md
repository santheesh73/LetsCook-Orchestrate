# Usage report

Source: `code/traces/llm_usage.jsonl` (10820 logged calls).
Prices: $2.0/M input, $10.0/M output. Standard rates confirmed by the user. Cached-input discounts are not applied, so the cost is a slight upper bound.

| model | calls | cache hits | tokens in | tokens out | retries | cost USD |
|---|---|---|---|---|---|---|
| gpt-6.1-sol | 8385 | 6538 | 487893 | 240287 | 105 | 3.3787 |
| gpt-6.2-sol | 2435 | 786 | 1517398 | 209833 | 0 | 5.1331 |

Total cost (upper bound): **$8.5118** of the $100 credit. Paid calls: 3496. Cached replays: 7324.
Average per scored request (500): $0.01702.

Phases: vision digests (88 assets, one call each), creative-reason wording, whole-rationale wording (about 500 drafts, three prompt versions), judge calibration (one holistic and two decomposed versions) and 60-case scored runs. Logged calls also include cached replays from tests and reruns.
A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte.
