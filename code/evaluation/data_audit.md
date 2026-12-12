# Data audit (scored requests, as of each request's cutoff)

- Deliveries with more than one outcome report by `as_of`: 114
- Of those, the authority rule picked a report other than the latest-dated one: 2 (e.g. [('case_164', 'delivery_923', 27, 23), ('case_323', 'delivery_1061', 27, 13)])
- Ad limits ignored (not yet in force or next-window/next-cycle/unapproved): {'not yet in force': 184}
- Resolved ad limits that are $0 (hard block) among candidate cells: 17
- Eligible candidate cells with NO scope cap and NO ad limit in force: 58 cells in 44 cases. Policy: no cap on record means the budget is the cap (kickoff 3.5, cap = min of the caps that exist). Judgement call: the data does not say such cells are unlimited; the alternative (fail closed) would change 21 scored allocations. Needs owner confirmation.
- Distinct limit-reason texts: 263; tier counts (1=signed/current, 2=provisional, None=excluded): {1: 213, 2: 22, None: 28}
- Outcome definitions treated as plain snapshots that match no known pattern (review): 11
  - Numerator for the old dashboard engagement rate. A session counted after 10 seconds on the page.
  - New Balance campaign outcome. A campaign-linked footwear purchase at a participating store.
  - Meesho campaign outcome. The first paid app order was delivered to an eligible new shopper.
  - Anker soundcore campaign outcome. A paid eligible AeroClip order remained after the return window.
  - Best Buy campaign outcome. One paid Garmin unit fulfilled before the promised date.
  - Lindt campaign outcome. A paid chocolate gift order fulfilled within the advertised deadline.
  - Square campaign outcome. A merchant received its first verified payment.
  - Google Pixel campaign outcome. A verified completion of the messaging feature demo.
  - Ford Pro UK campaign outcome. A company submitted an eligible E-Transit quote enquiry.
  - Dunkin’ campaign outcome. A first fulfilled order within 48 hours of the attributed new app install.

Adapter coverage: see adapter_coverage.md.
