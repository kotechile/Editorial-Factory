# 30-Day Radar — home_ops_execution (2026-12-03)

Window: 2026-11-03 → 2026-12-03. Sources: Home Lifestyle Intel MCP sweep (10 candidates, 30-day window). Dropped: kitchen design / wine-glass product roundups (Remodelista — no operational angle, not execution), carbon-capture demo in Canada (industrial, not home operations), Mantel CCS intensity (same). Older signals dropped: none in-window candidates below intensity 60.

## Raw signals

### S1 — Washington State will steer homeowners to heat pumps at AC failure/replacement
- URL: https://www.canarymedia.com/articles/heat-pumps/washington-will-push-homeowners-to-install-heat-pumps-when-acs-break
- Date: 2026-12-03
- Claims (from coverage, 2026-12-03 — primary verification pending):
  - $2,260 upfront premium for a heat pump vs. central AC, from a 2026 economic analysis commissioned by the Washington State Building Code Council.
  - Policy mechanism: when an AC breaks or is replaced, the state pushes the replacement decision toward a heat pump (code/permitting lever at the moment of equipment failure).
- Angle: permit-driven equipment replacement decisions at the failure moment (climate-zone preventative maintenance / contractor scope of work)
- Signal intensity: 86

### S2 — BAAJA energy permitting reform clears Congress (House 249–176)
- URL: https://www.canarymedia.com/articles/policy-regulation/major-energy-permitting-reform-bill-clears-congress (2026-12-01, House vote 249–176)
- Corroborating: https://www.canarymedia.com/articles/transmission/transmission-lines-winner-permitting-reform-bill (2026-12-02): Grid Strategies estimates data centers would pay ~$3.5B/yr in additional transmission service charges under BAAJA's "and" pricing.
- Date: 2026-12-01/02
- Claims: BAAJA passed the House 249–176; only 46 of 211 Democrats supported. Transmission interconnection is the biggest winner.
- Angle: permitting reform's downstream effect on residential interconnection / contractor timelines
- Signal intensity: 84

### S3 — ~25% of U.S. counties now restrict or ban solar/wind; Idaho's Bannock County reverses its ban
- URL: https://www.canarymedia.com/articles/clean-energy/idaho-county-overturns-clean-energy-ban
- Date: 2026-12-02
- Claims: ~25% of U.S. counties with a solar/wind ban or restriction, up from ~15% in 2023 (USA Today / Sabin Center); Bannock County, ID overturned its ban — a rare counter-trend reversal a homeowner must track before signing a rooftop contract.
- Angle: local permitting risk check before contractor contract signature
- Signal intensity: 84

### S4 — Massachusetts energy affordability bill faces a Jan. 5 reconciliation deadline
- URL: https://www.canarymedia.com/articles/affordability/time-running-out-massachusetts-energy-affordability-bill
- Date: 2026-12-02
- Claims: Final bill must be reconciled by Jan. 5 or lawmakers restart from scratch; bill touches residential energy affordability (rates/programs homeowners pay into).
- Angle: what a state bill's death/renewal means for homeowner bills and rebate programs
- Signal intensity: 80

### S5 — Home Assistant 2026.12 release ships (final release of the year)
- URL: https://www.home-assistant.io/blog/2026/12/02/release-202612/
- Date: 2026-12-02
- Claims: December 2026 release, final of the year (feature set to verify if used).
- Angle: home-automation ops / preventative maintenance tooling
- Signal intensity: 70 (weaker editorial hook; held as connective tissue only)

| # | Signal | Source URL | Date | Figure/Claim (primary anchors in parentheses) | Angle | Intensity |
|---|---|---|---|---|---|---|
| 1 | Washington State will push homeowners to heat pumps at AC failure/replacement | https://www.canarymedia.com/articles/heat-pumps/washington-will-push-homeowners-to-install-heat-pumps-when-acs-break | 2026-12-03 | $2,260 upfront heat-pump premium vs. central AC (2026 WA State Building Code Council analysis; primary: https://sbcc.wa.gov/sites/default/files/2026-06/ResNRG_pCBA_full_v2_062426.pdf); replacement decision forced at equipment-failure moment | permit-driven replacement decisions at failure moment | 86 |
| 2 | BAAJA energy permitting reform clears the House 249–176 | https://www.canarymedia.com/articles/policy-regulation/major-energy-permitting-reform-bill-clears-congress | 2026-12-01 | 249–176 House vote; only 46 of 211 Democrats in favor; transmission is the big winner; ~$3.5B/yr data-center transmission charges under 'and' pricing (Grid Strategies) | permitting reform → interconnection/inspection timelines | 84 |
| 3 | ~25% of U.S. counties restrict or ban solar/wind; Bannock County ID reverses its ban | https://www.canarymedia.com/articles/clean-energy/idaho-county-overturns-clean-energy-ban | 2026-12-02 | ~25% of counties with a solar/wind ban or restriction, up from ~15% in 2023 (USA Today/Sabin Center; primary count: https://www.usatoday.com/story/news/nation/2026/02/21/wind-solar-clean-energy-ban-trump/85952042007/); Bannock County reversal runs counter-trend | local permitting risk check before contract signature | 84 |
| 4 | Massachusetts energy affordability bill faces Jan. 5 reconciliation deadline | https://www.canarymedia.com/articles/affordability/time-running-out-massachusetts-energy-affordability-bill | 2026-12-02 | Final bill must be reconciled by Jan. 5 or lawmakers restart; bill touches residential rates/affordability programs | state bill deadline vs. homeowner bills and rebates | 80 |
| 5 | Home Assistant 2026.12 release ships, final release of the year | https://www.home-assistant.io/blog/2026/12/02/release-202612/ | 2026-12-02 | December 2026 release; feature set to verify if used | home-automation ops / maintenance tooling | 70 |

## Candidate Synthesis Pairs (seeded)
- S1 ⨂ S3: the replacement-moment code lever meets county-level bans — the homeowner's contract signature now sits between a state push and a local veto.
- S1 ⨂ S2: federal permitting reform + state replacement mandates — interconnection and inspection timelines are the variable contractors price.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=5 candidates=0 heuristic=- window=2026-11-03..2026-12-03 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->
