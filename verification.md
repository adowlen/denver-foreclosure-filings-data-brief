# Verification - Denver foreclosure filings

## Pre-flight audit
Script: code/pull_and_build.py (pull + audit + stats in one run, 2026-12-19). Output: data/audit_output.txt.
- Zero/null sentinel handling: no null filings or owner-occupied values in any year (0 nulls, all 178 tracts x 3 years); no sentinel codes present; zeros are real zero-filing tracts (28 in 2023, 37 in 2024, 27 in 2025) and are counted, not excluded. No rate denominator excludes an "unknown" category because none exists in these layers.
- Polarity / sentinel-filter check: no sentinel-based filter is used in this package, so no matched-vs-excluded sample applies.
- Numerator/denominator unit agreement: every rate is filings (count of filings in a tract-year) divided by owner-occupied housing units in the same tract-year layer. CATCH: the layers' own percentage field is stored as a proportion (0.0193), not a percent - verified by recompute: filings/owner-occupied reproduces the field to 0.0000 difference in all three years when read as a proportion, and differs by up to 3.30 points when read as a percent. All rates in the brief were recomputed from the counts and are labeled derived.
- Counter of unique values for categorical fields used: filings value counters per year recorded in data/audit_output.txt (top values); NBHD_NAME is the layer's own field, aggregated without a hardcoded filter.
- Tracts with zero owner-occupied units (3 in 2023/2024, 4 in 2025) carry no rate; they are excluded from rate rankings only, and their filings remain in all counts.

## Join hygiene
No join was performed. Neighborhood figures aggregate the tract layer's own NBHD_NAME field (match rate question does not arise). Physical scale: 178 tracts per year; owner-occupied units 159,483 (2023), 161,908 (2024), 163,555 (2025). Internal control: the two independent sources were cross-read without blending - tract sums 521/531/674 vs Trustee full-year 542/560/677 - and the difference is printed in the brief as a scope difference, which is the control result: the sources agree in direction and scale, and differ in count scope.

## Methods checklist
- Base rates and exposure: rates per owner-occupied home used throughout, not raw shares alone; counts printed with every rate. Renter-occupied distress is not measured by these layers; the brief says so and makes no claim about it.
- Direction of causality: no causal claim is made; the brief's interpretation section names servicer timing / backlog clearing as the strongest alternative explanation.
- Category and definition changes: the three yearly layers use the same field family; the filings field name varies by year and was mapped explicitly in code. The Trustee series is a separate scope and is never spliced into the tract trend.
- Exact date range: tract layers calendar 2023, 2024, 2025; Trustee figures are Jan-Nov 2026 with full-year comparators, labeled as such everywhere.
- Match rate: no join; not applicable (see join hygiene).
- Small counts: percentages on small counts carry the underlying count; tract rate rankings require at least 5 filings and at least 300 owner-occupied units, and the brief flags that tract rates move with a handful of filings. Group comparisons under about 30 cases (Goldsmith 6, Westwood tract 7) are printed with counts and the same caution.
- Official definitions: "foreclosure start" is used as the Trustee report uses it - the beginning of a proceeding - and the brief states a start is not a completed loss of a home.

## Sync gate
README dependency list (python3, pandas, requests, matplotlib, Pillow) matches the imports in code/pull_and_build.py, code/charts.py, and code/hero_composite.py. Every number in brief-draft.md was cross-checked against stats.json after the final build (citywide sums, rates, neighborhood counts and rates, shares, tract figures, Trustee figures against sources.md).

## Story gate
Thesis (recorded before analysis, 2026-12-18 pick + currency check): filings rose sharply in 2025 and 2026 starts have nearly matched all of 2025, with pressure concentrated in far-northeast and west neighborhoods.
Cold reader (saw only the finished brief): point returned - "Denver foreclosure starts jumped in 2025 and kept rising into 2026, concentrated in Gateway - Green Valley Ranch, Montbello, and a few west/southwest neighborhoods, though still far below 2008 levels" - matches the thesis in substance. Most memorable number: 675, the headline figure. Bored/lost point: the tract-level rate list blurred after the clearer neighborhood figures - fixed in this run by trimming that bullet to the single strongest tract example with the full table pointed to the repo data; no figure changed.
Human-scale conversion: about 1 filing per 243 owner-occupied homes in 2025 and about 1.8 filings per day on the tract scope, both labeled derived in the brief.
