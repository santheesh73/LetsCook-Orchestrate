# Architecture (target, with the as-built status at bank-v0)

"The model investigates, code proves." One-way typed flow: `Contract -> EvidenceView -> Findings -> Allocation + Facts -> Row`.

```
1 PARSE        model parses EVERY request -> Contract; ADAPT + scanner check it independently
2 LOAD         tool registry = the only door to data; cutoff, authority tiers, supersession, opened-records ledger, media, unread register
3 INVESTIGATE  model tool loop (cap 8), tools = engines, claim binding, completeness guard
4 DECIDE       code only: metrics -> gates -> planner (greedy | net_value | volume | quoted_block | menu) -> optimality check
5 WRITE        claim ledger -> model writes text -> code checks every number and id
6 CHECK        run-time validator (refuses to write) | offline: scorer, optimality, metamorphic, citations, calibrated judge
```

| Stage | Files | Status at bank-v0 | Built in |
|---|---|---|---|
| 1 PARSE | `scanner.py`, `adapter.py`, `templates.json`, `compiler.py` | regex + templates decide; `compiler.py` exists but the agent never calls it | S4 |
| 2 LOAD | `db.py`, `evidence.py`, `digests.py` | tiers/supersession/cutoff are inside `Evidence`; `comparisons.py`, `creative.py`, `menu.py` still read the DB directly; no ledger; media read from a prebuilt `digests.json` | S2, S3 |
| 3 INVESTIGATE | `comparisons.py`, `creative.py` | rule-based; no model, no loop | S5 |
| 4 DECIDE | `metrics.py`, `calculators.py`, `planner.py`, `menu.py`, `blocks.py`, `tolerance.py`, gates in `agent.py` | done and tested; optimality check is offline only | S6 |
| 5 WRITE | `claims.py`, `renderer.py`, `wording.py` | code renders text; the model rewords drafts and falls back silently | S7 |
| 6 CHECK | `writer.py`, `types.py`, `evaluation/` | schema validation per cell; independent verifier offline; no refuse-to-write gate | S8 |

Boundary: the model decides which evidence to open, how to read language, whether arms can be pooled, whether a peer is comparable,
which creative detail to cite, and wording. Code decides every number, every eligibility and limit check, the allocation and its
optimality, and checks every number and ID in any model text against the claim ledger and the opened-records ledger.

Failure rules: missing key stops the run; failed model call or loop cap flags the row (`code/evaluation/flags.csv`) and fails closed;
unresolved parse leaves the affected scope unallocated; corrupt media goes to `unread.csv`; data is never placed in a system prompt.
Full gap list and step plan: `RECONSTRUCTION.md`. Requirements and tests: `REQUIREMENTS.md`.

## As built after R2 (S1 to S8)
| Stage | Module | Who decides |
|---|---|---|
| PARSE | parse.py (+ adapter.py, scanner.py as checkers) | model reads the request; scanner and ADAPT check it; a resolve call must quote the source |
| LOAD | tools.py, media.py | code: cutoff inside loaders, opened-records ledger, unread register |
| INVESTIGATE | investigate.py | model opens evidence (cap 8 steps); code binds findings, downgrades unsafe verdicts, guards completeness |
| DECIDE | metrics.py, gates.py logic in agent.py, planner.py, optimality.py | code only; certificate runs on every row |
| WRITE | wording.py | model rewords code-rendered text; code checks numbers, quotes, ids; one retry then flag |
| CHECK | writer.py (run time), evaluation/ (offline) | code: refuses to write a bad run |

Known limits (docs/EXCEPTIONS.md): findings do not gate funding (EX-4); case_570 placement note (EX-5); 10 requirement test names are
marked NOT WRITTEN YET in REQUIREMENTS.md (adversarial and label tests belong to R4/R5).
