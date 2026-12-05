# Evergreen Brief: outdoor_power_equipment — 2026-12-05
**Archetype:** evergreen
**Vertical:** outdoor_power_equipment
**Persona:** homeowner_pro
**Decision the reader is facing:** When the storm passes and the pack is drained, can he top it up in the unheated garage between passes — or does cold charging quietly cost him runtime he can never buy back?
**Durability:** The figures are physics and manual limits, not model-year pricing: lithium chemistry delivers roughly half its capacity at deep-freeze temperatures and makers' chargers refuse or throttle packs outside fixed temperature windows. Model years change; the windows in these manuals do not. Manual ranges and the charger's behaviour are stated as of 2026-12-05 retrieval.
**De-dup:** Nearest prior artifact: 2026-11-07_your-mowers-145-minute-charge-trap (charge-clock mechanism on mowers, not cold chemistry) and 2026-12-05_your-snow-blower-discount-expired-first (buy-window pricing). This piece is the temperature mechanics — the charge/use window mismatch and cold capacity loss — which neither artifact covers.
**Thesis:** Cold doesn't stop a battery snow blower at the motor — it stops the charger and quietly halves the pack, so the machine that ran all morning won't take a charge in a garage that sits below the makers' 40–41°F charging floor.

**Lead:** Vertical's own beats — `primary_angles` row "cold-weather failure modes: what actually stops a battery blower at -10C" — plus the persona's want for "payback math, gotchas": the gotcha here is that the charging window is far narrower than the operating window, and charging a frozen pack can permanently cost runtime.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Toro SnowMaster e24 60V interactive operator's manual (manuals.toro.com) | https://manuals.toro.com/244577/index.html | 2026-12-05 | Charge/store the battery pack at 5°C (41°F) to 40°C (104°F); use the machine at -30°C (-22°F) to 49°C (120°F); charging time increases outside that range | vendor claim |
| 2 | DeWalt official — Best Practices For Battery Life (dewalt.ca) | https://www.dewalt.ca/en-ca/resources/highlights-news/featured-articles/best-practices-for-battery-life | 2026-12-05 | Batteries below 40°F will not take a full charge; charging outside the 40°F–105°F range can result in a permanent loss of run-time | vendor claim |
| 3 | Battery University BU-502: Discharging at High and Low Temperatures | https://batteryuniversity.com/article/bu-502-discharging-at-high-and-low-temperatures | 2026-12-05 | A battery that provides 100% capacity at 27°C (80°F) will typically deliver only 50% at –18°C (0°F) | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Cold-weather failure modes: the charge/use window mismatch and cold capacity loss | 9 | 9 | 9 | 8 | 8.7 | **winner** |
| Battery platform trap: five-tool cost across EGO/Greenworks/DeWalt/Ryobi | 8 | 7 | 5 | 8 | 6.9 | dropped — price anchors are client-rendered vendor pages |
| Buy-window timing: markdown vs paying peak | 7 | 4 | 6 | 8 | 6.1 | dropped — this morning's news artifact already owns it |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:46a5a52e37" dedup="matched a prior artifact: 2026-11-07_your-mowers-145-minute-" window_days=180 checked_at=2026-12-05T19:03:22+00:00 -->
<!-- evergreen-gate:end -->
