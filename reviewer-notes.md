# Reviewer notes - Denver foreclosure filings

Thesis (recorded before analysis, from the 2026-12-18 pick and currency check): filings rose sharply in 2025 and 2026 starts have nearly matched all of 2025, with pressure concentrated in far-northeast and west neighborhoods.

Claims most likely to be challenged:
- The two-scope structure: tract sums (521/531/674) vs Trustee full-year counts (542/560/677) differ. Both are printed under their own labels everywhere, including on the chart; a reader who blends them will misread the trend.
- Small-count tract rates: Goldsmith Tract 69.02's 1.94% rests on 6 filings. Counts are printed with every rate; neighborhood rates are the headline geography.
- "Start, not a lost home" framing: the datasets record starts only; no outcome claim is made.

Methods checks that could not be completed:
- No join to assessor sales / bought-at-the-peak cohorts was performed in this package (the pick named it as context); the fusion test remains open and is noted as a follow-up, not a finding.
- Cold-reader check: see verification.md.

Surprising finding: the tract layers' percentage field is stored as a proportion, not a percent - caught by the pre-flight recompute (see verification.md).
