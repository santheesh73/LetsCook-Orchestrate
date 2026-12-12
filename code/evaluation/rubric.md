# AI judge rubric (0 = missing or wrong, 1 = partly, 2 = fully)

| Dimension | Question the judge answers |
|---|---|
| ask_coverage | Does the row answer every ask in the client's question (decision, test, creative, peer, comparison)? |
| faithfulness | Does every number and status in the rationale match the row's own metrics (no swapped entities, no pending shown as confirmed)? |
| decision_explanation | Does it say what was funded or not funded and why, in plain words? |
| comparison_level | Are comparison claims no stronger than the evidence (descriptive vs supported vs isolated)? |
| test_design | If a test is proposed: one varied element, held-fixed items, a decision rule on both metrics, cost and budget fit? Score 2 when no test was asked. |
| creative_grounding | Are creative claims tied to a cited timestamp, copy line or visible detail? Score 2 when none was asked. |
| client_usefulness | Could a marketing lead act on this without reading the data? |

The judge only scores. It never edits output. Dimensions that fail calibration (detection < 0.9 or false alarms > 0.1)
are advisory and are marked as such in `ai_eval.md`.
