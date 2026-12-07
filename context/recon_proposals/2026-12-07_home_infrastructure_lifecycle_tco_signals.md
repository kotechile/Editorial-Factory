# Signals: home_infrastructure_lifecycle_tco — 2026-12-07

**Window:** 2026-11-07 → 2026-12-07 (30 calendar days)
**Queries run:** 4 web-search angles (smart home/HVAC heat pump news, home solar battery news, winter heating bill forecasts, heat-pump electricity rates November 2026)
**Persona:** pro_homeowner. **Surface:** wellroost.com.

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Home-battery/solar economics reset: the 30% federal Section 25D Residential Clean Energy Credit terminated for systems placed in service after 2025-12-31 (One Big Beautiful Bill Act, signed 2025-07-04), and the in-window explainer maps what replaced it — commercial 48E ownership means a third-party-owned battery still captures the 30% while a cash/loan buyer pays full price (~$11,000 for a typical unit) | https://www.gosolardmv.com/news/home-battery-backup-in-the-dmv-rebates-and-costs-in-2026 | 2026-12-03 | 25D terminated for homeowner-owned systems placed in service after 2025-12-31; Section 48E still claimable by commercial entities that own residential battery systems; typical battery ~$11,000 before state/utility incentives; DMV-region rebate landscape varies by side of the Potomac | Solar and backup battery payback models | 90 |
| 2 | Massachusetts winter heat-pump seasonal electricity rates returned November 1, 2026, running through April 30, 2027 for Eversource, National Grid and Unitil heat-pump customers | https://www.mass.gov/info-details/residential-electric-seasonal-heat-pump-rates | 2026-11-01 (rate activation; page current) | Residential customers of Eversource, National Grid, Unitil using a heat pump for home heating qualify; already-enrolled households automatically receive the updated winter rate starting Nov 1, 2026; heat-pump water heater alone does not qualify; National Grid warns the rate may take 1–2 billing cycles (6–8 weeks after Mass Save rebate processing) to appear | Smart home and HVAC transition TCO break-even timelines | 84 |
| 3 | Ofgem confirmed the Q1 2027 (Jan–Mar) UK energy price cap at £2,166/year for a typical dual-fuel household, up from £1,723 — and the electricity-to-gas price ratio the whole heat-pump break-even case hangs on moved | https://www.energyswitch.co.uk/guides/best-heat-pump-tariff-uk | 2026-11-25 (Ofgem confirmation date) | Cap +26%: GB average electricity 32.69p/kWh from 32.63p/kWh (Jan 1–Mar 31, 2027 window); electricity-to-gas price ratio falls from 3.30 to 2.98, so the heat-pump SPF required to break even against a gas boiler drops from 2.97 to 2.68; 0% VAT on domestic electricity Oct 1, 2026–Mar 31, 2027; fixed heat-pump tariffs (Cosy, EDF, E.ON Next) priced against the cap | Smart home and HVAC transition TCO break-even timelines | 80 |
| 4 | Heat-pump penetration in new US homes has risen to nearly 48% over four years (trade roundup item, needs primary figure before any headline uses it) | https://www.linkedin.com/pulse/heat-pump-news-daily-november-27-2026-jaro-yan-4hfre | 2026-11-27 | "Heat Pump Penetration in New U.S. Homes Rises to Nearly 48% Over Four Years" — roundup restatement; primary source (Census/NAHB or AHRI) not yet fetched | The 10-year home capex roadmap | 70 |

**Dropped / out-of-window:** EIA Winter Fuels Outlook 2026–27 (released 2026-10-06 — 62 days before the window; next EIA update 2026-12-08 is tomorrow's news, this run's window closes first); Rheem IBS 2026 heat-pump/ProTerra product announcements (International Builders' Show coverage predates the window); NEADA November Winter Heating Forecast (2026-11-10 — in-window, but the 2026-11-23 run already published the fuel-split angle: "Your Fuel Decided Your Winter Bill: $686 or $2,977" and "Your $6.19 Oil Heat" — do not repeat).

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=4 candidates=1 heuristic=0.79-0.79 window=2026-11-07..2026-12-07 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

| Pair | Signals | Shared axis | Contrasting axis | Anchor URLs | Heuristic | Flags |
|---|---|---|---|---|---|---|
| 1 | #1 ⨂ #3 | electrification_subsidies_x_utility_rates | A: Solar and backup battery payback models | B: Smart home and HVAC transition TCO break-even timelines | https://www.gosolardmv.com/news/home-battery-backup-in-the-dmv-rebates-and-costs-in-2026 https://www.energyswitch.co.uk/guides/best-heat-pump-tariff-uk | 0.79 | prior_cycle_token_overlap:energy|price|typical |

**Heuristic terms (advisory):**
- #1: token_coverage=0.5 intensity=0.85 angle_fit=1.0 contrast=1.0 → 0.79 (electrification_subsidies_x_utility_rates)
<!-- synthesis-seed:end -->
