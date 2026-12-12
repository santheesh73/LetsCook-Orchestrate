# Let's Cook: design notes and decisions

## Deviations and open decisions (verified against the data)

- **case_59, ad_102 reservation value.** The kickoff quotes +31.75; the stated rule floor(135 x 220 / 1024.2) = 28
  outcomes gives +26.00 (31.75 needs 29). ad_101 (+46.65) matches. The decision is the same either way.
- **Eligible scopes with no cap and no ad limit on record** (58 cells in 44 scored cases, none in the samples).
  Chosen reading: cap = min of the caps that exist, so the budget is the cap (kickoff section 3.5). The alternative
  (fail closed) would change 21 scored allocations. Needs the owner's confirmation.
- **Block cases:** 20 found by wording, the kickoff expects 21. "At most one" alone does not make a block.
- **Min-outcome rule** ("at least N confirmed outcomes before funding an unproven option") is applied to every
  candidate cell; the data does not define "unproven" separately.
- **Free-text fields** in `comparisons_json` (`finding`, `varied`, `held_fixed`) and creative entries are generated
  from records and templates, so their wording differs from the hand-written worked plans; IDs, arms, numbers,
  timestamps and cost fields match.

## Not built

LLM compiler runs, vision digests of the 60 images and 28 videos, the open-ask tool lane, the LLM wording layer and
the calibrated LLM judge: all need an API key, which the build environment did not have. Language comparison
(catalog copy script vs the audience language setting) and worst-case tolerance cohorts are done in code.
Creative entries cite exact lines, timestamps and assets but do not describe what a shot visually shows.
