# Evergreen Brief: property_loss_insurance_mitigation — 2026-12-02
**Archetype:** evergreen
**Vertical:** property_loss_insurance_mitigation
**Persona:** pro_homeowner
**Decision the reader is facing:** Whether to spend $1,500–$3,500 on a flow-based automatic shutoff valve this year, at renewal, before a carrier requires one or a pipe fails while nobody is home.
**Durability:** The claim-frequency and severity tables are the industry's 2020–2024 average (published 2025); the device cost band is quoted as of July 2026; the premium-credit convention (3–10%) is current broker guidance. All three move slowly: claim severity trends up a few percent a year, valve prices are stable, and the carrier-requirement trend only widens. Still correct in 12 months with the as-of dates stated.
**De-dup:** Nearest prior artifact for this vertical in the last 180 days: 2026-11-18 (claim counting — how many claims end a policy) and 2026-10-21 (percentage deductible vs average claim size). This piece prices a *preventive device's payback*, not the policy mechanics: the mechanism is expected-annual-loss avoided vs device cost and premium credit, which no prior brief or published article argues (grep for "shutoff" in published/ returns only `published/2026-10-06_water-leak-monitor-rate-threshold.md`, a smart_home_telemetry piece about *alert thresholds*, cross-vertical — checked-and-dropped: it never prices the valve against incidence and severity).
**Thesis:** A flow-based shutoff's premium credit is $52–$174 a year on the average $1,737 premium — 8.6 to 67 years of payback on a $1,500–$3,500 device — so the credit alone never justifies the valve; what does is the claim math (water damage runs 1.42 times per 100 house-years at $17,240 paid, cutting payback to 3.6–14.3 years) plus insurability, where large and seasonally empty homes are increasingly *required* to have one.

**Lead:** The vertical's own primary_angles row "water-loss claim math: annual incidence, deductible, and the payback period on an automatic shutoff valve" (context/verticals.json), un-taken by the last seven briefs; the persona's wants (pro_homeowner: "which preventive spend is worth it before renewal").

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Insurance Information Institute — Facts + Statistics: Homeowners and Renters Insurance | https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance | 2026-12-02 | 1.42 water damage and freezing claims per 100 house-years (2020–2024); water claim severity $17,240 (2020–2024) | measured |
| 2 | Insurance Information Institute — Facts + Statistics: Homeowners and Renters Insurance (premium table) | https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance | 2026-12-02 | U.S. average homeowners premium $1,737 (2025) | measured |
| 3 | Latent Insurance — Smart Water Shutoffs, Leak Sensors & the Discounts HNW Carriers Give for Them | https://www.latentinsure.com/blog/water-leak-detection-insurance-discounts | 2026-12-02 | flow-based shutoff installed cost $1,500–$3,500; premium credits commonly 3%–10% (as of July 2026) | vendor claim |
| 4 | EPA WaterSense — Fix a Leak Week | https://www.epa.gov/watersense/fix-leak-week | 2026-12-02 | average household leaks waste more than 9,300 gallons a year; 9% of homes leak 50+ gallons a day | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Shutoff-valve payback: incidence × severity × device cost × credit | 9 | 9 | 8 | 8 | 8.5 | **winner** |
| Wildfire defensible-space spend and insurability at renewal | 8 | 7 | 4 | 7 | 6.5 | dropped — the ember/defensible-space hosts (nfpa.org, readyforwildfire.org, usfa.fema.gov, calfire) are all unreachable to the verifier per casebook 2026-10-16 probe |
| Flood-rider vs contents cleanup cost | 7 | 8 | 5 | 6 | 6.6 | dropped — floodsmart.gov subpages unreachable; flood is a separate peril beat already covered 2026-10-28 |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=3 hosts=3 decision="sha1:8a54cb091c" dedup="matched a prior artifact: 2026-11-18" window_days=180 checked_at=2026-12-02T20:11:36+00:00 -->
<!-- evergreen-gate:end -->
