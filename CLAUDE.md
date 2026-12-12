@AGENTS.md

# Standing rules for Let's Cook (instructions only; AGENTS.md wins on any conflict)

1. Log every turn to `log.txt` in the AGENTS.md format, with the real current UTC time, and show the last 15 lines at the end of the turn.
2. Tests first: name the REQ ids from `code/docs/REQUIREMENTS.md`, write the tests, show them failing, implement, paste the real pytest output.
3. No regression: after each step run `python3 -I code/main.py --sample` and `python3 -I code/evaluation/score.py --vs code/evaluation/baselines/bank-v0.json`; explain and fix any drop before the next step.
4. Proof before "done": paste command output. A known gap is fixed or recorded in `code/docs/EXCEPTIONS.md` with a pinning test and an estimate of affected rows.
5. Claims in the data (deck credit, copied counts, `changed_element`, peer results, city names) are never copied as the answer.
6. No fitting: no constants, phrases or IDs tuned to sample rows; label every number `measured (run)`, `chosen (why)` or `borrowed (source)`. Never tune on `holdout` labels.
7. Type hints, functions under about 40 lines, one stage per module. `dataset/` is read-only. Root `output.csv` comes only from `python3 code/main.py`.
8. If a bug survives two attempts, stop, split the task or rewrite the REQ, and ask.
9. Never type the owner's email or any API key. Calls use `OPENAI_API_KEY=proxy-injected`; the proxy supplies the real key. Do not use subagents.
