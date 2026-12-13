# Let's Cook final audit — 2026-12-13T06:26:51Z
**Auditor:** the builder session (Session B), not an independent reviewer. Label this as a self-audit. All recomputation scripts were written against SQLite and the CSVs (`/tmp/audit/recompute.py`, `/tmp/audit/placement.py`); none imports `code/letscook/`.

## Verdict: NOT READY (one P0)
The files are valid and reproducible, and every feasibility, budget, cap, limit, metric and citation check passes. One scored-column defect remains: **the planner ignores the "Placement approval requires the shipped creative to use …" requirement**, so when two ads tie exactly on cost it funds an ad that does not meet the requirement. I could confirm at least 9 rows as wrong by reading the ad copy and creative digests, and 4 more need a human decision. No placement-fit logic exists in `code/letscook/`, and the evaluator still says PASS 500 because it does not check placement fit. This is decision logic after the freeze, so I did not change it.

## Scorecard
| Area | Result | Evidence |
|---|---|---|
| A1 output.csv | PASS | sha256 `29d29b551051af67…` equals README; header equals dataset/output.csv; 500 records in input order, 0 dup/extra; 0 CR, no BOM; every _json cell compact array of objects; two fresh cache replays (`/tmp/audit/o1.csv`, `o2.csv`) and a clean-room replay are byte-identical |
| A2 code.zip | PASS | 12,289 files, zip test ok; README, main.py, requirements, letscook/, evaluation.md, usage_report.md, scored traces, digests, templates, cache/ all present; no dataset/.git/venv/pycache/zip/output.csv/log.txt (only `config.example.env`, no values). Clean room: replay 500 rows, 0 failed, same sha; pytest 183 passed 1 skipped; no key-shaped strings, no email addresses |
| A3 chat_transcript.zip | PASS | log.txt and agent-trace.zip at the root, both open; scans clean |
| B tests | PASS | repo: pytest 184 passed, ruff clean; evaluator contract_errors=0 PASS 500; samples allocations 37/37, unallocated 37/37, metrics 270/270 (own script) |
| C recompute (500 rows) | PASS | budget identity 0 fails; ineligible scope 0; non-campaign/peer ad 0; over scope cap 0; over ad limit 0; $0-limit funded 0; funded not confirmed/passing 0; CPO and secondary values match to 2 dp except menu rows case_293/case_442 (projected counts, expected). 9 "unfunded room" hits (207, 221, 332, 333, 375, 392, 416, 523, 82) are auditor false alarms: each question has a shared cap and the funded total equals the latest shared cap (105/115/105/135/130/125/125/105/110) |
| D placement fit | **FAIL (P0)** | see below |
| E answers / wording | PASS with one note | case_643 now says worst case 3% misses the 2% limit (the earlier wrong "no ad passed" text is gone) |
| F docs | not fully checked | hash in README matches; STATUS/EXCEPTIONS not re-read line by line |

## D. Placement-fit result
Of 31 placement-requirement rows, 27 have an exact tie on cost per outcome between the two candidate ads, so the requirement is the only intended decider (my recompute). The funded ad does not change with the requirement: case_64 (requirement "views-without-conversions copy") and case_572 (requirement "sandbox publish walkthrough copy") fund the same ad_132 with the same two candidates, and case_157 ("browsing wording") and case_242 ("early-access drop wording") both fund ad_98. Both requirements cannot be met by the same ad.
| Verdict | Cases |
|---|---|
| Wrong, verified by reading copy/digests | 132 (needs Apple Watch; funded AirPods ad_11, ad_09 is the watch), 236 (needs the clip; funded ad_12 with no media, ad_13 is the video), 242, 267, 572, 599 (needs "no checklist"; funded ad_61 mentions a checklist), 610, 171, 452 (needs Parbhani + storefront; funded ad_71 is Nashik; no compliant passing ad, so no spend) |
| Probably wrong, needs your call | 61 (explainer; ad_64 reads closer), 451, 625, 75 (depend on signed notes I did not re-read) |
| Likely wrong, not re-verified | 101, 303, 614 |
| Right (checked) | 157, 64, 595 |
| Not checked in detail | 162, 237, 257, 276, 304, 326, 407, 516, 570, 581 (ties; right only if the funded ad meets the requirement) |
| case_138, case_638 | not ties; funded ads are the cheapest passing; no requirement mismatch found, but their signed-note terms were not re-read |
Evaluator: `evaluation.md` verdicts all PASS, so none of this is flagged.

## Output classification (approximate)
- **Supported:** at least 491/500 (500 − 9 verified wrong); 484 if all 7 probable/likely rows are wrong.
- **Unambiguous:** about 466/500 (also removing about 20 exact-tie rows that are right only by tie-break, 2 exact-tie rows outside the placement set, and the 5 rows whose parse was not `agreed`; overlap not computed).
- **Remaining:** about 34/500 (placement wrong 9, probable/likely 7, tie-break luck about 14, parse disputes 5; overlaps unresolved).

## Findings
1. **[P0][verified bug] Placement requirement ignored** — rows above; fix: read the requirement clause, require the candidate's copy/digest to match it before the cost tie-break, fund nothing when none matches (case_452), add a golden test and an independent evaluator check.
2. **[P2][compliance]** Committing the three zips and output.csv follows your request but AGENTS.md says to keep generated submission files out of version control.
3. **[P2][known]** EX-9 cost guard, EX-10 booking quote support, EX-4 findings never move allocation, 5 loop-cap flags (all pinned in EXCEPTIONS.md).

## What is solid
Format, reproducibility, packaging, feasibility, metrics, citations, samples 37/37 · 37/37 · 270/270, tests and lint.
