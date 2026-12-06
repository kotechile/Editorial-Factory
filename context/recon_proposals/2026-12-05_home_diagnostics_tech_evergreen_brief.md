# Evergreen Brief: home_diagnostics_tech — 2026-12-05

**Archetype:** evergreen
**Vertical:** home_diagnostics_tech
**Persona:** homeowner_pro
**Decision the reader is facing:** Does the humidity number on my thermostat, dehumidifier or hygrometer deserve action — a sensor that reads several points wrong either runs a dehumidifier all winter for nothing or holds the basement in mold territory — so the owner needs one free calibration and a defensible set point.
**Durability:** The 75% salt point is a physical constant of a saturated sodium chloride solution that does not reprice; the 30–50% RH comfort band and the colder-climate heating-season footnote are federal program guidance that has been stable for a decade. Still true in 12 months. Figures are as of 2026-12-05 (the Sensirion ±1.8% RH spec is a current part's published spec; part lifecycles are the only figure here that can move, and the article marks it as such).
**De-dup:** Nearest prior artifact in the last 180 days is published/2026-10-25_your-50-meter-reads-78-its-metal.md ("Your $50 meter reads 78%: its metal") — that piece argues the *material* moisture meter (pinless index vs pin percentage in wood and drywall). This piece is about *air* relative humidity: the number a thermostat or dehumidifier displays and acts on. Different instrument, different physics, different decision; also checked-and-dropped the bootleg-ground tester mechanism (published 2026-11-08_your-16-53-tester-blind-spot.md) and the thermal accuracy-vs-price angle (three thermal artifacts already in published/, including today's 2026-12-05_audit-credit-died-116-camera.md).
**Thesis:** A consumer humidity display is the least audited instrument in the house: its sensor is specified to a tolerance wider than the decisions made on it, one free table-salt calibration exposes the offset, and the set point it feeds should be a band (30–50% RH, lower in a cold heating season) rather than a single number.

**Lead:** §2 lead — the persona's `wants` ("payback math, gotchas, code/incentive reality") from context/personas.json, crossed with the vertical's own beat of instrument accuracy versus price (primary_angles) and the founder's standing position that a measurement must earn the decision it drives. Every other instrument class in the vertical's angle list is already argued in `published/` (see De-dup); the air-RH instrument is the one gap the corpus itself exposes. Checked-and-dropped candidates and their collisions are in the candidate table below.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | ENERGY STAR (U.S. EPA/DOE program), dehumidifier guidance page | https://www.energystar.gov/products/dehumidifiers | 2026-12-05 | 30% to 50% RH is the generally recommended indoor band; above it may promote mold growth, and in colder climates the heating-season level should be lower | measured |
| 2 | Sensirion SHT41 product page (the reference digital humidity sensor family used in modern consumer and HVAC sensors) | https://www.sensirion.com/products/catalog/SHT41 | 2026-12-05 | ±1.8% RH accuracy (max ±2.5% RH) is what the industry's reference chip family promises — and cheaper displays embed older or unspecified silicon | vendor claim |
| 3 | the-weather.com, "How to Calibrate a Hygrometer: The Salt Test (75% Rule)" | https://the-weather.com/how-to-calibrate-hygrometer-salt-test | 2026-12-05 | A sealed bag with damp table salt equilibrates to ~75% RH and holds it while undissolved crystals remain; the 6–8 hour reading difference is the gauge's calibration offset | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The humidity display nobody audits: salt-test calibration + a band set point (30–50% RH) for the dehumidifier decision | 9 | 9 | 6.5 | 8.5 | 8.3 | **winner** |
| Outlet and circuit analyzers: finding a bootleg ground before the inspector does | 8 | 9 | 7 | 7 | 7.9 | dropped by hand — mechanism already argued in published/2026-11-08_your-16-53-tester-blind-spot.md |
| Instrument accuracy versus price: why a $250 and a $1,200 thermal imager disagree | 7 | 7 | 6 | 6 | 6.5 | dropped by hand — third re-argue of a thermal-camera mechanism (published 2026-11-22, 2026-12-05) |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:f553c1ae12" dedup="matched a prior artifact: 2026-10-25_your-50-meter-reads-78-" window_days=180 checked_at=2026-12-05T19:35:17+00:00 -->
<!-- evergreen-gate:end -->
