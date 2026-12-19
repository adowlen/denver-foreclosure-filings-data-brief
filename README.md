# Denver Foreclosure Filings - Machine Readable

Denver foreclosure starts, January-November 2026, and filings by census tract, 2023-2025.

Headline: 675 foreclosure starts in Jan-Nov 2026 (Denver Public Trustee), within 2 of the 677 recorded for all of 2025. Tract geography through 2025: filings rose from 521 (2023) to 674 (2025); Gateway - Green Valley Ranch held 81 filings and Montbello 59 in 2025. A foreclosure start is the beginning of a proceeding, not a completed loss of a home.

## Contents
- brief-draft.md - the brief
- charts/ - chart_two_scopes_trend.png (two sources, separately labeled), chart_neighborhoods_2025.png
- hero.png - headline graphic
- stats.json - every figure in the brief
- data/ - tract pulls per year, tract panel, neighborhood table, audit output
- code/ - pull_and_build.py, charts.py, hero_composite.py
- sources.md, verification.md, reviewer-notes.md, social-drafts.md

## Dependencies
python3, pandas, requests, matplotlib, Pillow

## Reuse and citation
Licensed CC BY 4.0 (see LICENSE). Please cite: Machine Readable, "Denver Foreclosure Filings" (2026-12-19), https://github.com/adowlen/denver-foreclosure-filings-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
