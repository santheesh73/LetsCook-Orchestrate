@AGENTS.md

# Standing rules for Let's Cook (instructions only; AGENTS.md wins on any conflict)

1. **Transcript:** append each turn to `log.txt` in the AGENTS.md format with the real current UTC time, and end each turn by showing the last 15 lines of `log.txt`.
2. **Tests first:** every change names its REQ ids from `code/docs/REQUIREMENTS.md`. Write the tests, show them failing, implement, then paste the real pytest output.
3. **No regression:** after every step run `python3 -I code/main.py --sample` and `python3 -I code/evaluation/score.py --vs code/evaluation/baselines/bank-v0.json`. A drop in any numeric column is explained and fixed before the next step.
4. **Proof:** never say "done" without command output. A known gap is fixed, or recorded in `code/docs/EXCEPTIONS.md` with a test that pins current behaviour and an estimate of affected rows.
5. **Claims are not proof:** a claim in the data (deck credit, copied count, `changed_element`, peer result, city name) is never copied as the answer.
6. **No fitting:** no constants, phrases or ids fitted to sample rows; templates are general patterns with no case values. Label every number in code `measured (run)`, `chosen (why)` or `borrowed (source)`. Never tune on `holdout` labels.
7. **Style and data:** type hints everywhere, functions under about 40 lines, one stage per module. `dataset/` is read-only. Root `output.csv` comes only from `python3 code/main.py`.
8. **Extra tests instead of a second model:** the reviewer is also Claude and can share blind spots, so S2, S4, S5 and S6 each add at least one test built from an invented case, not from sample rows (REQ-X1 to REQ-X4).
9. **When stuck:** if the same bug survives two attempts, stop, split the task or rewrite the REQ, and ask.
10. **Roles:** Session B (builder) writes code and never reviews its own work; reviews happen in Session R. Do not use subagents: their turns may not reach `log.txt`.
11. **Secrets:** never type the owner's email address or any API key. Model calls use `OPENAI_API_KEY=proxy-injected`; the proxy supplies the real key.
