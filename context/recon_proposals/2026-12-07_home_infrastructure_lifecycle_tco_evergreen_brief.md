# Evergreen Brief: home_infrastructure_lifecycle_tco — 2026-12-07
**Archetype:** evergreen
**Vertical:** home_infrastructure_lifecycle_tco
**Persona:** pro_homeowner
**Decision the reader is facing:** A homeowner who heats with a heat pump (or is pricing one) must decide whether the winter operating-cost line on the quote or in their head is real — and whether they are enrolled in the seasonal heat-pump rate their utility now owes them. Enrollment, not equipment, is the ten-minute decision that changes every winter bill through April 30.
**Durability:** The load-bearing facts are tariff and regulatory structure, not a one-week headline: Massachusetts is the first state to require major utilities to offer a seasonal heat-pump rate (a structural precedent other winter-peaking states can copy), the rate recurs every November 1–April 30 season, and the winter 2026-27 rates were fixed by DPU orders effective October 1, 2026. Time-bound figures carry `as of` dates (winter 2026-27 season; DPU orders of September 30, 2026). Still correct in 12 months as a decision rule: check the tariff you'll actually be on, not a flat blended rate.
**De-dup:** `published/2026-11-02_your-heat-pump-cuts-everyone-13` covered the *system-wide* rate effect (RMI: heat pumps cut everyone's rate ~13% in summer-peaking states) — not the individual enrolled-household tariff. `published/2026-11-23_your-fuel-decided-your-winter-bill` covered the NEADA fuel split ($686 vs $2,977), the fuel-choice decision — not the tariff-on-your-meter. `published/2026-10-03_heat-pumps-cheaper-to-run-pricier-to-buy` covered the run-vs-buy trade. This piece settles the third leg: the optional seasonal rate itself — who gets it, what it is worth per kWh and per season, and why the quote math is wrong without it. No prior artifact in this vertical or sibling briefs (checked last 180 days) anchors on the MA seasonal heat-pump rate.
**Thesis:** The most expensive line in a heat-pump TCO is the winter electric bill priced at the wrong tariff — Massachusetts now requires its major utilities to sell winter power cheaper to heat-pump homes (cutting delivery to $0.02476/kWh against $0.06777 for National Grid's enrolled households this season), the first winter returned more than $37 million to more than 65,000 households, and the second round of cuts just went deeper — so the break-even arithmetic only holds if the household is enrolled, and enrollment is the cheapest dollar-for-dollar decision in the whole transition.
**Lead:** The vertical's `primary_angles` list "smart home and hvac transition tco break-even timelines"; the persona's `wants` ("TCO depreciation math, local-first reliability") name exactly the tariff-vs-quote decision this settles. Source of topic: the vertical's own primary angle, grounded in the 2026-12-07 signals sweep (signal #2) — not an invented topic.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | The Duck Curve (citing M.D.P.U. No. 1-26-I, effective Oct 1, 2026, filed in D.P.U. 26-78) | https://theduckcurve.com/posts/national-grid-massachusetts-heat-pump-winter-rate-approved | 2026-12-07 | $0.02476/kWh heat-pump base distribution (Nov 1–Apr 30) vs $0.06777 default R-1; a 3-ton enrolled household pays $71.05 less on a 1,652 kWh November bill, a 5-ton $143.70 less on a 3,341 kWh January bill; orders issued September 30, 2026 | measured (tariff rows quoted verbatim) |
| 2 | Canary Media | https://www.canarymedia.com/articles/heat-pumps/massachusetts-increase-winter-heat-pump-rates | 2026-12-07 | More than 65,000 Massachusetts households enrolled last winter; the reduced rates saved them more than $37 million in total; Massachusetts became the first state to require major utilities to offer a lower seasonal rate for heat-pump households; National Grid's and Unitil's even lower winter prices take effect Nov. 1 | measured (news report of DPU outcome) |
| 3 | Green Retrofit Guide | https://greenretrofitguide.com/massachusetts-heat-pump-rates-2026 | 2026-12-07 | National Grid winter transmission charges drop from $0.055 to $0.02 per kWh; Unitil's drop from $0.042 to $0.015 per kWh; second round of cuts, effective November 1, 2026; Eversource had already cut both distribution and transmission the prior winter | measured (regulatory change summary) |
| 4 | MassHVAC (calculator, citing each utility's published winter savings) | https://masshvac.com/resources/heat-pump-operating-cost-calculator | 2026-12-07 | Eversource publishes about $430 in seasonal savings (~$72/month); heating-season effective rates ≈ $0.28/kWh Eversource, $0.24 National Grid, $0.22 Unitil | vendor/utility-published claim — flagged, secondary support only |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The seasonal heat-pump rate: enrollment decides the TCO | 9 | 8 | 8.5 | 9 | 8.6 | **winner** |
| Water-heater replacement under the 2029 UEF 2.30 floor | 9 | 9 | 8.5 | 9 | 8.9 | refused — retread of `published/2026-10-26_you-are-pricing-the-fuel-not-the-tank` (same 430.32 floor, same formula; refused again on 2026-11-23) |
| Solar/battery payback after §25D termination | 8 | 8 | 3.5 | 8 | 5.9 | dropped — installed-cost figures remain unfetchable at primary hosts (2026-11-23 finding) |
| 10-year capex roadmap framework | 8 | 9 | 4 | 7 | 6.9 | dropped — member-asset theses (windows, septic, condenser, battery) each already published within 180 days |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=4 decision="sha1:dbc999a4e2" dedup="matched a prior artifact: 2026-11-02_your-heat-pump-cuts-eve" window_days=180 checked_at=2026-12-07T19:07:10+00:00 -->
<!-- evergreen-gate:end -->
