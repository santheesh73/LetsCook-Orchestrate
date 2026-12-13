# FIT repeatability (measured)

Three judge runs on the 74 requests whose question or signed note carries a creative requirement: run 0 is the shipped run (cached), runs 1 and 2 are cold calls (`--no-cache`, a copy of the cache, parse and investigate off so only FIT calls the model). A row agrees when every run lets the same set of ads through.

- Agreement over all three runs: **61/63** on the rows with a verified requirement; **45/47** on the decisive rows (a model verdict excluded one candidate); 72/74 on all triggered rows.
- The two cold runs against each other (the unbiased figure, because run 0 was tuned until the known rows came out right): 73/74 triggered rows, 62/63 verified-requirement rows.
- Cost of runs 1 and 2: $0.97 for 148 paid fit calls (source: `code/traces/llm_usage.jsonl`).

## Rows where the runs disagree

### case_61
- run 0: ('ok', 'ad_64') - ad_63 no fit (copy=no: '') | ad_64 FITS (copy=ok: 'New to the DraftKings fantasy app? Eligible adults can download it and')
- run 1: ('ok',) - ad_63 no fit (copy=no: '') | ad_64 no fit (copy=no: 'New to the DraftKings fantasy app? Eligible adults can download it and')
- run 2: ('ok',) - ad_63 no fit (copy=no: '') | ad_64 no fit (copy=no: 'New to the DraftKings fantasy app? Eligible adults can download it and')

### case_581
- run 0: ('ok', 'ad_67') - ad_67 FITS (media_kind=ok: 'media: video (1 files)'; visual=ok: 'Getting together over the holidays? Look for the featured Red Bull mul') | ad_68 no fit (media_kind=ok: 'media: video (1 files)'; visual=no: 'Picking up drinks for the weekend? Check whether the featured Red Bull')
- run 1: ('ok',) - ad_67 no fit (media_kind=ok: 'video (1 files)'; visual=no: '') | ad_68 no fit (media_kind=ok: 'video (1 files)'; visual=no: '')
- run 2: ('ok', 'ad_67') - ad_67 FITS (media_kind=ok: 'media: video (1 files)'; visual=ok: 'Getting together over the holidays? Look for the featured Red Bull mul') | ad_68 no fit (media_kind=ok: 'media: video (1 files)'; visual=no: '')

## Rule applied (FIT_VOTE = 3, `chosen`: odd count for a majority)

The row verdict is the majority of the three runs. No majority, or a majority that funds against a minority that says no ad fits, is unstable: the scope books nothing and the row says "placement fit not stable across runs". The votes are cached (`cache_extra=vote1`, `vote2`), so replay is deterministic. `code/tools/seed_fit_votes.py` copied the two cold responses to those keys; no model call was made to seed them.
