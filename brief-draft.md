# Denver foreclosure filings: the 2025 jump, mapped by tract

**One-line summary:** Denver's Public Trustee recorded 675 foreclosure starts in January-November 2026, within 2 of the 677 recorded for all of 2025; in the tract geography, which runs through 2025, filings rose from 521 in 2023 to 674 in 2025, with Gateway - Green Valley Ranch and Montbello holding the largest counts.

A foreclosure start is the beginning of a proceeding. It is not a completed loss of a home.

## The citywide trend (Public Trustee series)

The Denver Public Trustee's Monthly Activity Report for November 2026 reports:

- 675 new foreclosure starts, January-November 2026, against 602 in the same months of 2025 (derived: +73, +12.1%).
- Full-year starts of 677 in 2025, 560 in 2024, and 542 in 2023.
- November 2026 alone: 49 starts, against 55 in November 2025 and 76 in October 2026. The year-to-date increase narrowed in November.
- Historical scale from the same report: 581 starts in 2019 and 6,145 in 2008. The current counts sit far below 2008 levels and above the 2019 count.

## The geography (tract layers, through 2025)

Denver's foreclosure-filings-by-tract layers cover 178 census tracts for each of 2023, 2024, and 2025. Their filing sums are 521 (2023), 531 (2024), and 674 (2025). These sums differ from the Trustee's full-year counts (542, 560, 677) because the two sources count on different scopes; this brief does not blend them, and the chart prints each series under its own source label.

- The tract sum was near flat from 2023 to 2024 (+10), then rose 143 in 2025 (derived: +26.9% on the tract scope).
- Derived citywide tract rate: filings per owner-occupied home rose from 0.33% in 2023 (521 of 159,483) to 0.41% in 2025 (674 of 163,555). Human scale, derived: about 1 filing for every 243 owner-occupied homes in 2025, or about 1.8 filings per day on the tract scope.
- 88 of 178 tracts recorded more filings in 2025 than in 2023.

## Where filings concentrated in 2025

By neighborhood, from the tract layers (counts are filings; rates are derived as filings divided by owner-occupied units in the same tracts):

- Gateway - Green Valley Ranch: 81 filings, 12.0% of the tract-scope total (derived), at a derived rate of 0.69%. Its four highest tracts recorded 24, 20, 20, and 17 filings.
- Montbello: 59 filings, at a derived rate of 1.00% (59 of 5,901 owner-occupied homes).
- Westwood recorded the highest derived rate among neighborhoods with at least 10 filings: 1.15% (24 of 2,095).
- The five neighborhoods with the largest counts (Gateway - Green Valley Ranch, Montbello, Hampden, Windsor, Hampden South) held 222 of 674 filings, 32.9% (derived).
- At tract level, the highest derived rate on a tract with at least 5 filings and at least 300 owner-occupied homes was Census Tract 83.86 in Montbello (17 filings, 1.93% derived); full tract table is in the repo data. Small counts: tract rates move materially with a handful of filings, and the underlying counts are printed with every rate in this brief.

## What this might mean

One reading is that filing pressure, after two flat years on the tract scope, rose in 2025 and continued rising into 2026 on the Trustee series, concentrated in the far northeast and in a small set of west and southwest neighborhoods. The strongest alternative explanation is composition: filings can rise because a small number of lenders or servicers changed filing timing, or because a backlog cleared, without any change in underlying household distress; these datasets record filings, not household finances, and cannot separate those explanations. The tract geography also lags the citywide count by a year, so the 2026 increase cannot yet be placed on the map from these sources.

## Who can act

- **Denver Department of Housing Stability (HOST):** controls foreclosure-prevention outreach and counseling referrals. Concrete action: direct prevention outreach and counselor capacity to the tracts and neighborhoods named above, where filing rates per owner-occupied home are highest. Cost class: low-cost operational change (targeting of existing programs). Outcome measure: filings per owner-occupied home in the named tracts, from the next yearly tract layer and the Trustee monthly series.
- **Colorado General Assembly (session opens January 13, 2027):** controls state foreclosure process and homeowner-protection law. Concrete action: any filing-process or cure-period change can be sized against the Trustee series baseline printed here (675 starts, Jan-Nov 2026). Cost class: major policy change. Outcome measure: monthly starts in the Trustee report.
- **Denver Public Trustee:** controls the monthly series itself. Concrete action: publish the tract layer for 2026 on the same schedule as the monthly report, closing the one-year geography lag. Cost class: low-cost operational change. Outcome measure: presence of a 2026 tract layer in the Denver Open Data Catalog.

## Methods and limits

- Sources: Denver Open Data Catalog tract layers c2023/c2024/c2025ForeclosureFilingsByTract (ArcGIS FeatureServer layer 1, services1.arcgis.com/zdB7qR0BtYrg0Xpl), 178 tracts each year, pulled 2026-12-19; Denver Public Trustee Monthly Activity Report, November 2026.
- The tract layers' own percentage field is stored as a proportion (for example 0.0193), not a percent. Every rate in this brief was recomputed from filings and owner-occupied units and is labeled derived.
- No dataset join was performed. Neighborhood figures aggregate the tract layer's own NBHD_NAME field.
- A filing is a start, not an outcome: this brief makes no claim about how many starts ended in a completed foreclosure, a cure, or a sale.
- Exposure: rates use owner-occupied units as the denominator because filings in these layers attach to owner-occupied housing stock as published; renter-occupied distress is not measured by these layers and no claim about it is made.
