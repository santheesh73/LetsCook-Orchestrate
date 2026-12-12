# Adapter coverage and top-100 templates (needs human review)

Scored clauses by kind: {'context': 611, 'rule': 469, 'ask': 643, 'definition': 471}
Rule/ask clauses matched deterministically (recurring template with a family): 1007/1112 = 90.6%
  of which rule clauses only: 394/469 = 84.0%; recurring-template rate (any family): 1031/1112 = 92.7%
Requests with every rule/ask clause matched: 431/496
Registry size 216; families: {'limit': 9, 'open_ask': 113, 'fill_available_room': 2, 'client_need': 9, 'min_confirmed_outcomes': 1, None: 12, 'quoted_block': 2, 'settled_secondary': 2, 'test': 45, 'net_value_reservation': 3, 'outcome_definition': 10, 'test_price': 2, 'language': 3, 'tolerance': 2, 'no_new_reports': 1}

Review status: NOT YET REVIEWED by a human. LLM drafting pass: pending (no OPENAI_API_KEY).

| # | count | kind | family | template |
|---|---|---|---|---|
| 1 | 44 | ask | open_ask | Explain which breakdown matters. |
| 2 | 40 | ask | open_ask | Can we commit the last <USD> today? |
| 3 | 40 | rule | min_confirmed_outcomes | Require at least <N> confirmed outcomes before funding an unproven option. |
| 4 | 34 | ask | open_ask | Which version should we fund, where, and how much? |
| 5 | 34 | rule | fill_available_room | Account note: Use the available room in each approved market where the delivery-level results support it. |
| 6 | 34 | ask | test | Give the current rollout allocation and recommend a comparison if it addresses the question. |
| 7 | 30 | ask | open_ask | What can we claim and where could we repeat it? |
| 8 | 30 | ask | open_ask | Report both completed arms and what actually changed. |
| 9 | 30 | ask | test | Propose one follow-up A/B test on the rollout-ready creative. |
| 10 | 21 | rule | outcome_definition | Use paid, fulfilled orders for a featured Coastal Collection product after accounting for returns. |
| 11 | 20 | rule | settled_secondary | Use the settled historical secondary rate to check eligibility. |
| 12 | 20 | ask | test | What can we commit now, and what should happen to the test? |
| 13 | 20 | rule | client_need | Account note: Recommend a follow-up creative test for <AD> only if the current cohort has a settled count of zero. |
| 14 | 20 | ask | open_ask | Which existing ad can we fund under the placement review, and what exactly should we keep visible? |
| 15 | 19 | ask | test | Can we use <BRAND> to set an engagement target for the next creative test? |
| 16 | 18 | rule | limit | The shared cap covers <AD> and <AD> together. |
| 17 | 18 | rule | limit | The shared cap published and effective on <DATE> was <USD>. |
| 18 | 18 | rule | limit | The shared cap published and effective on <DATE> is <USD>. |
| 19 | 18 | ask | open_ask | Can the team apply the proposed creative edit in <PLACE> before the next flight? |
| 20 | 14 | rule | fill_available_room | Use the mature evidence to fund the approved rollout placements in <PLACE> and <PLACE> up to their applicable caps. |
| 21 | 14 | rule | test | Assess a separate test slot in <PLACE> using the balance after those rollout allocations. |
| 22 | 14 | rule | test | Specify the comparison, what would justify switching, and whether the budget and any stated review date support it. |
| 23 | 13 | rule | outcome_definition | Count eligible Stack Leatherette orders that were paid for, fulfilled, and kept after the return window. |
| 24 | 12 | ask | open_ask | Where should the next <USD> go? |
| 25 | 10 | rule | quoted_block | Book at most one complete block at its signed amount. |
| 26 | 10 | rule | quoted_block | For each block, divide its quoted budget by the historical spend on that ad and multiply by the qualifying outcomes from that same delivery. |
| 27 | 10 | rule | net_value_reservation | The reservations are full-budget alternatives. |
| 28 | 10 | rule | limit | Use at most one and leave the budget unallocated if neither offers positive net value. |
| 29 | 10 | rule | net_value_reservation | For each, project whole qualifying outcomes by multiplying its reservation price by historical outcomes per historical ad dollar and rounding down. |
| 30 | 10 | rule | net_value_reservation | Use the signed contribution per qualifying order before incentives, subtract the per-order incentive in this request, then subtract the reservation price from t |
| 31 | 10 | rule | outcome_definition | The audited rate must be at least <PCT>. |
| 32 | 8 | rule | test_price | A useful comparison requires at least <USD> of media per arm. |
| 33 | 6 | rule | limit | This request is to maximize the contribution from retained eligible units while preserving our service limit. |
| 34 | 6 | ask | open_ask | Which product should lead? |
| 35 | 6 | rule | test_price | A useful comparison requires at least <USD> of media per arm plus a one-time <USD> setup fee. |
| 36 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for fulfilled featured multipack orders and caps the stock-related cancellation rate at <PCT>? |
| 37 | 2 | rule | client_need | The client needs retained Fold8 switcher orders and wants a plan before the booking deadline. |
| 38 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for first verified two-channel cross-posts? |
| 39 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for receipt-verified eligible in-store purchases? |
| 40 | 2 | rule | None | Use the <PLACE> receipt pilot to reserve the next slot. |
| 41 | 2 | rule | None | Check the signed storefront artwork clearance for the next booking and say what must be displayed if you fund either supplied caption. |
| 42 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for households with four active lines and completed ports? |
| 43 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for receipt-verified eligible in-store purchases and caps the invalid campaign-code rate at <P |
| 44 | 2 | ask | open_ask | Would explaining the first session more plainly improve verified opens? |
| 45 | 2 | ask | open_ask | Which additional spend can we actually use for first submitted reviews of passing agent changes before the next operating cutoff? |
| 46 | 2 | ask | open_ask | Should the draft-to-publish step appear before the high-level benefit? |
| 47 | 2 | ask | open_ask | Which client spend still makes sense for retained eligible Air Monarch IV orders? |
| 48 | 2 | ask | test | Which version can we buy, what did the completed trial establish, and how would you test a single creative edit next? |
| 49 | 2 | ask | open_ask | Which client spend still makes sense for first paid delivered eligible app orders? |
| 50 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for first submitted reviews of passing agent changes? |
| 51 | 2 | rule | outcome_definition | Divide audited QR sessions initiated at signed <PLACE> campaign posters by all audited QR sessions attributed to the ad, including sessions that never submitted |
| 52 | 2 | rule | None | Match the current handoff to the actual shoe still before choosing a budget plan. |
| 53 | 2 | ask | test | Explain the result of the completed test and propose a next edit that preserves the approved SKU presentation. |
| 54 | 2 | ask | test | How many dollars can go into next week’s budget to support first submitted reviews of passing agent changes, and how would you test the second variant later? |
| 55 | 2 | rule | test | The draft creative question is ‘should the ad show a passing test result before the demo preview?’ The test is awaiting approval. |
| 56 | 2 | rule | outcome_definition | Count a paid fulfilled basket only while it retains an eligible featured Creme Bar after returns and substitutions. |
| 57 | 2 | rule | client_need | The client needs first fulfilled orders and wants a plan before the booking deadline. |
| 58 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for net fulfilled featured <BRAND> units? |
| 59 | 2 | ask | test | Recommend a text-only A/B test for the workspace prompt. |
| 60 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for fulfilled featured multipack orders? |
| 61 | 2 | ask | open_ask | How should we split <USD> across the two approved markets for retained orders containing a featured Creme Bar? |
| 62 | 2 | ask | open_ask | Which client spend still makes sense for retained Soundgear Clips orders? |
| 63 | 2 | rule | test | Use the experiment delivery and household eligibility audit to specify any rerun. |
| 64 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for first verified assigned workflows after install and caps the workflow verification failure |
| 65 | 2 | ask | open_ask | Which additional spend can we actually use for net fulfilled featured <BRAND> units before the next operating cutoff? |
| 66 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for confirmed free-gift claims? |
| 67 | 2 | rule | client_need | The client asks whether to revise the next creative after a disappointing launch for attended qualified demos. |
| 68 | 2 | rule | None | <BRAND> wants more first purchases to stay sold after the returns window. |
| 69 | 2 | ask | test | Propose a test that gives buyers a size cue earlier. |
| 70 | 2 | rule | None | The <PLACE> <BRAND> account must reserve one workspace creative. |
| 71 | 2 | ask | test | Explain what the readout supports and give a follow-up test for the eligible edit. |
| 72 | 2 | rule | None | <BRAND> needs a <PLACE> four-line placement after the inventory handoff. |
| 73 | 2 | ask | test | Compare what the two delivered cuts actually show, reconcile the account terms, and decide what to reserve. |
| 74 | 2 | ask | test | Explain the historical result and design a useful next test. |
| 75 | 2 | rule | outcome_definition | Credit one household after four eligible lines are active and the required transfers finish within seven days of the ad click. |
| 76 | 2 | rule | client_need | The client needs unique intended PDF downloads and wants a plan before the booking deadline. |
| 77 | 2 | ask | open_ask | Which client spend still makes sense for net fulfilled featured <BRAND> units? |
| 78 | 2 | ask | open_ask | Should holiday pickup availability lead the ad? |
| 79 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for attended qualified demos? |
| 80 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for verified first published working projects? |
| 81 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for fulfilled paid featured-drink orders and caps the paid pickup cancellation rate at <PCT>? |
| 82 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for retained orders containing a featured Creme Bar? |
| 83 | 2 | ask | test | How many dollars can go into next week’s budget to support verified first published working projects, and how would you test the second variant later? |
| 84 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for attended qualified demos and caps the qualified demo no-show rate at <PCT>? |
| 85 | 2 | ask | open_ask | Which additional spend can we actually use for unique confirmed AI factory guide downloads before the next operating cutoff? |
| 86 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for net contribution from retained Coastal Collection orders and caps the Coastal Collection r |
| 87 | 2 | ask | open_ask | Does it give us a usable benchmark for this client, and where should we spend for retained eligible case orders? |
| 88 | 2 | ask | open_ask | Does moving the first-order cue earlier reduce low-intent installs? |
| 89 | 2 | ask | open_ask | Which client spend still makes sense for confirmed free-gift claims? |
| 90 | 2 | rule | test | Use the completed comparison and the latest returns review to decide what goes live, and say what the test supports even if the better sales result cannot ship. |
| 91 | 2 | rule | outcome_definition | The account counts one eligible request per household within seven days. |
| 92 | 2 | ask | open_ask | Which creative should get the money, and which reported counts support the plan? |
| 93 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for unique confirmed AI factory guide downloads? |
| 94 | 2 | ask | test | Which client spend still makes sense for first completed assigned test-mode checkouts? |
| 95 | 2 | ask | open_ask | Should retailer availability appear before the festive montage? |
| 96 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for fulfilled featured multipack orders? |
| 97 | 2 | ask | open_ask | Where would the next spend be backed by the most efficient qualified delivery for first verified assigned workflows after install? |
| 98 | 2 | ask | open_ask | Which client spend still makes sense for retained Fold8 switcher orders? |
| 99 | 2 | rule | client_need | The client needs net contribution from retained eligible playsets and wants a plan before the booking deadline. |
| 100 | 2 | ask | open_ask | Which creative earns the next <USD> when the client is optimizing for net fulfilled featured <BRAND> units and caps the late gift fulfillment rate at <PCT>? |
