# Usage report

Source: `code/traces/llm_usage.jsonl` (53969 logged calls).
Prices: $2.0/M input, $10.0/M output. Standard rates confirmed by the user. Cached-input discounts are not applied, so the cost is a slight upper bound.

| model | calls | cache hits | tokens in | tokens out | retries | cost USD |
|---|---|---|---|---|---|---|
| gpt-6.1-sol | 50748 | 43298 | 6594440 | 1044528 | 219 | 23.6342 |
| gpt-6.2-sol | 3221 | 966 | 1838242 | 269268 | 0 | 6.3692 |

Total cost (upper bound): **$30.0033** of the $100 credit. Paid calls: 9705. Cached replays: 44264.
Average per scored request (500): $0.06001.

Phases: vision digests (88 assets, one call each), request parsing and resolve calls, the investigate tool loop (R3 full run), creative-reason wording, whole-rationale wording (about 500 drafts, three prompt versions), judge calibration (one holistic and two decomposed versions) and 60-case scored runs. Logged calls also include cached replays from tests and reruns.
A rerun with the cache present makes zero paid calls and reproduces `output.csv` byte for byte.
