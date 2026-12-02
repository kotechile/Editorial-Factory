# Evergreen Brief — warehouse_automation_robotics_capex (2026-12-02)

**Archetype:** evergreen
**Vertical:** warehouse_automation_robotics_capex
**Persona:** ops_leader
**Decision the reader is facing:** Whether to budget the AMR fleet payback on sticker price alone or on total cost of ownership — i.e., what the integration, maintenance, facility-modification and lease/RaaS premium legs add, and how the buy/lease/RaaS choice changes both the cash curve and the version risk when the robotics market is scaling fast.
**Durability:** These are structure, not news: the integration 20–40%-of-hardware and maintenance 10–15%-of-purchase rules, the 40–60% capex share of 10-year TCO, and the buy/lease/RaaS trade-offs are standing cost-structure norms as of the 2026 pricing guides fetched 2026-12-02. Only the dollar price bands ($25k–150k AMR, $2k–8k/mo RaaS) are 2026-vintage and are labeled "as of" the December 2026 guide; none of the structure expires inside 90 days.
**Thesis:** The AMR payback model that clears a CFO's second question is a TCO model: budget integration at 20–40% of hardware cost, maintenance at 10–15% of purchase price per year, expect the upfront capital to be only 40–60% of what the system costs over a 10-year horizon, and choose buy/lease/RaaS by workflow certainty — pilot on RaaS or lease, convert to purchase once the workflow is proven for 12+ months — because RaaS is cheaper to start but usually costs more over 3–5 years.
**Lead:** The vertical's primary_angles entry "amr fleet payback period calculator equipment lease maintenance facility modifications and labor turnover savings" (context/verticals.json) plus the ops_leader persona's standing want for P&L-grounded capital math. Evidence gathered from the CXTMS 2026 AMR ROI-assumptions analysis, the Hexxabotics TCO explainer, the PickTheRobot 2026 warehouse-robot cost guide, and Reeman Robotics' AMR ROI calculator guide.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | CXTMS — ROI Model for AMRs in Warehouses: Payback Period Assumptions (2026) | https://cxtms.com/blog/amr-roi-model-warehouse-payback-period-assumptions-2026 | 2026-12-02 | Budget 20–40% of hardware costs for integration (WMS modifications, Wi-Fi, floor prep, safety); annual maintenance contracts typically run 10–15% of purchase price; a projected 12-month payback can stretch to 36 when assumptions are optimistic | industry practice model |
| 2 | Hexxabotics — What is total cost of ownership for warehouse automation? | https://hexxabotics.com/blog/what-is-total-cost-of-ownership-for-warehouse-automation | 2026-12-02 | Upfront capital investment represents only 40–60% of what a system actually costs over a 10-year horizon; operating costs over 10 years can reach 1.5–2× the original capital outlay; AS/RS lifespan typically 10–15 years | cost-structure model |
| 3 | PickTheRobot — Warehouse robot cost: AMR, AGV & RaaS (2026) | https://picktherobot.com/blog/warehouse-robot-cost-2026 | 2026-12-02 | AMR units $25,000–$150,000 (2026 typical USD); RaaS roughly $2,000–$8,000 per robot per month; integration + WMS connectors $15,000–$100,000 first deployment; annual maintenance roughly $2,000–$12,000 per robot; buy = lowest total cost over 4–6 years at high utilization, RaaS = lower upfront but higher over 3–5 years | market pricing guide (as of 2026) |
| 4 | Reeman Robotics — AMR ROI Calculator: how to model payback for your first fleet | https://reemanbot.com/th/posts/amr-roi-calculator-how-to-model-payback-for-your-first-fleet | 2026-12-02 | 88% of manufacturers identify ROI uncertainty as a major barrier to automation adoption; typical payback 12–24 months with ROI above 250% across multi-shift transport deployments; an incomplete model turns a projected 12-month payback into ~36 months | vendor-cited industry data |

**De-dup:** `2026-10-07_warehouse-pick-error-tax-payback` owns the error-rate-as-capital-budget thesis — this brief excludes the mispick leg entirely. `2026-11-25` evergreen owns the labor-replacement-stream leg. `2026-10-19_four-warehouses-halve-stock` is an outcomes piece, not a cost-structure model. No published artifact in this vertical (or anywhere in `published/`, grepped) prices the AMR TCO legs — integration share, maintenance share, 10-year capex share — or argues the buy/lease/RaaS decision by workflow certainty. No cannibalization in the last 180 days.

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The AMR TCO legs: integration, maintenance and the 10-year capex share, and how buy/lease/RaaS changes the payback curve | 9 | 9 | 9 | 9 | 9.0 | **winner** |
| The pick-and-pack error tax revisited with fresh 2026 cost data | 8 | 9 | 8 | 8 | 8.2 | dropped — re-argues `2026-10-07_warehouse-pick-error-tax-payback` |
| NRF returns burden as the automation trigger | 7 | 7 | 8 | 7 | 7.2 | dropped — retail-returns thesis, weaker fit to the capex-amortization beat |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=4 decision="sha1:c48eaba160" dedup="matched a prior artifact: 2026-10-07_warehouse-pick-error-ta" window_days=180 checked_at=2026-12-02T19:33:27+00:00 -->
<!-- evergreen-gate:end -->
