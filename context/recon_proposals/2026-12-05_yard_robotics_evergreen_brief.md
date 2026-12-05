# Evergreen Brief: yard_robotics — 2026-12-05
**Archetype:** evergreen
**Vertical:** yard_robotics
**Persona:** homeowner_pro
**Decision the reader is facing:** Whether the slope on my lot rules out a robot mower — settled before ordering, because the vendor's max-slope percentage is a dry-turf spec cell, the manual carries a second, stricter number (a cross-slope and damp-grass limit), and the owner can measure the actual grade in ten minutes with a level and a tape.
**Durability:** Slope ratings are physics, not marketing cycles — a vendor's 40%/45%/70% ratings and a manual's damp-grass caveat stay true for years, unlike prices or module lineups; the only time-bound element is the model names, so figures are stated *as of* 2026-12-05 spec pages and manual editions.
**De-dup:** `2026-12-05_your-mower-costs-less-than-one-module` is this vertical's nearest prior artifact and it prices hardware tiers — slope appears only as a one-line spec note. This brief argues a measurement method against a spec cell, not a price. Also checked and dropped: `2026-11-07_mowers-2cm-dies-under-trees` (correction data and canopy — a sky problem, not a grade problem), `2026-10-24_your-1-acre-mowers-04-acre-trap` (area-rating derating), `2026-11-22_your-snow-cores-1300-apart` (snow modules). A corpus grep for `slope` across `published/` shows no article whose thesis is the slope rating; the nearest mentions are incidental.
**Thesis:** A robot mower's maximum-slope percentage is a dry-turf spec cell measured straight up the fall line, but the same maker's manual carries a stricter operational number — the Husqvarna 105's 25% working-area limit collapses to a 15% cross-slope limit in damp conditions — so the owner who measures the lot's actual grade with a tape (rise over run, per USGS) buys the right machine instead of returning one that stalls on the hill.

**Lead:** The vertical's own angle list ("wire-free navigation on a real lot" family), read against the persona's `wants` (payback math, gotchas, code/incentive reality): every prior artifact priced or positioned the machine, none taught the owner to measure the one site condition that kills robot-mower installs. The evidence was found by re-probing vendor spec pages and ManualsLib-hosted operator manuals, which the fetch path reaches as plain text.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Kress — KR172 ½-acre RTKⁿ robotic mower product page, spec table | https://www.kress.com/en-us/kress-rtk%E2%81%BF-%C2%BD-acre-robotic-lawn-mower-kr172 | 2026-12-05 | 40% — the spec table's Maximum slope figure for the KR172 | vendor claim |
| 2 | Husqvarna US — robotic lawn mowers category page | https://www.husqvarna.com/us/products/robotic-lawn-mowers/ | 2026-12-05 | 70% — AWD models navigate slopes up to 70% (35 degrees), standard models up to 45% (24 degrees) | vendor claim |
| 3 | Husqvarna Automower 105 operator's manual (ManualsLib) | https://www.manualslib.com/manual/1127233/Husqvarna-105.html | 2026-12-05 | 25% — the working-area limit ("slope up to 25 cm every metre (25%)"); steeper areas must be demarcated by the boundary wire | vendor claim |
| 4 | Husqvarna Automower 105 operator's manual (ManualsLib), installation section | https://www.manualslib.com/manual/1127233/Husqvarna-105.html | 2026-12-05 | 15% — the boundary wire should not cross a slope steeper than 15%; the mower has difficulty turning there, especially in damp conditions | vendor claim |
| 5 | USGS — To Determine Percent of Slope and Angle of Slope | https://www.usgs.gov/educational-resources/determine-percent-slope-and-angle-slope | 2026-12-05 | 140% — the USGS worked example (700 ft rise over 500 ft run) that defines percent slope as rise divided by run times 100 | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The slope rating is a fall-line spec cell: vendor maxima (40–70%) vs the manual's stricter 15% cross-slope/damp-grass limit, and how to measure your own grade | 8 | 9 | 8 | 8 | 8.3 | **winner** |
| Per-acre-year consumables: blade sets and the year-four battery | 8 | 8 | 5 | 8 | 7.0 | dropped — already argued by `2026-11-21_your-mowers-313-year-four-battery`; no new fetchable evidence |
| Installation audit: gate width, dock clearance, buried irrigation | 9 | 8 | 3 | 8 | 7.2 | dropped — third refusal: requirement numbers remain in PDF manuals the fetch path cannot read |
| Robot snow clearing vs plow contract vs heated mats | 8 | 6 | 6 | 7 | 7.0 | dropped — covered by `2026-11-22_your-snow-cores-1300-apart` and the outdoor_power_equipment mat article |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=5 fetched=5 sources=4 hosts=4 decision="sha1:a0935ace5a" dedup="matched a prior artifact: 2026-12-05_your-mower-costs-less-t" window_days=180 checked_at=2026-12-05T18:32:53+00:00 -->
<!-- evergreen-gate:end -->
