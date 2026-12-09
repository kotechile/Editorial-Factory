# Evergreen Brief — warehouse_automation_robotics_capex (2026-12-09)

**Archetype:** evergreen
**Vertical:** warehouse_automation_robotics_capex
**Persona:** ops_leader
**Decision the reader is facing:** Whether to buy storage density (an ASRS / cube-system capital build) or keep expanding manual racking — i.e., at what pallet volume, SKU count and land/lease cost does the ASRS position premium ($300–$800 installed vs $50–$150 per racking position) pay for itself in reclaimed floor area, and below what volume the manual rack stays the right answer.
**Durability:** Structure, not news: the density ratios (30–40% of floor area consumed by forklift aisles; 40–60% vs 80–90% vertical utilization; ~1.6–2× equivalent capacity on the same footprint; up to 4× bin density for cube storage), the installed cost bands per position, and the sub-3,000-position floor for crane economics are standing engineering and cost norms as of the 2026 guides fetched 2026-12-09. None of it expires inside 90 days.
**Thesis:** Manual racking is priced per position; ASRS is priced per position but repaid per square foot — so the decision is not throughput, it is what your floor area costs. The break-even is three numbers: how many of your positions are long-tail SKUs that eat racking instead of throughput, what your industrial lease costs per square meter, and whether you are above the ~3,000-position floor below which crane economics rarely work.
**Lead:** The vertical's primary_angles entry "financial modeling for fulfillment centers manual picking workflows vs amr and asrs capital deployment" (context/verticals.json), unserved: `2026-12-02_warehouse-amr-tco-payback` owns AMR TCO and buy/lease/RaaS; no published artifact prices the ASRS-vs-manual-racking density decision.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | GO ASRS — Pallet ASRS: Storage and Retrieval Systems Guide | https://goasrs.com/pallet-asrs-systems-guide | 2026-12-09 | Installed cost $300–$800 per pallet position vs $50–$150 for conventional racking; cubic utilization 80–85% (ASRS) vs 30–40% (conventional); forklift aisle 3.5m vs 1.5m; 10,000 sqm holds 15,000–25,000 pallets conventional vs 40,000–80,000 ASRS; payback 3–5 years; below 3,000 pallet positions crane-system economics rarely work; total system cost $3M–$15M for 5,000–20,000 positions | industry cost guide (integrator-published ranges) |
| 2 | DNC Automation — ASRS vs Traditional Racking | https://www.dnc-automation.com/asrs-vs-traditional-racking | 2026-12-09 | Traditional racking uses 40–60% of vertical height vs 80–90% for ASRS; aisle space consumes 30–40% of floor area; a 10,000 m² / 20,000-position warehouse stores 35,000–40,000 equivalents after ASRS conversion; manual 50–100 order lines/hour/operator vs 200–800 for ASRS; accuracy 95–98% manual vs 99%+ ASRS; travel time is 60–70% of an operator's shift | industry comparison (integrator-published) |
| 3 | AutoStore — The Overlooked 80: Why Your Slow-Moving SKUs Deserve More Attention | https://www.autostoresystem.com/insights/the-overlooked-80-why-your-slow-moving-skus-deserve-more-attention | 2026-12-09 | Cube storage achieves up to 4× more bins per square foot than traditional shelving or racking; roughly 20% of SKUs drive 80% of throughput while the long tail takes ~80% of warehouse space for ~20% of revenue; long-tail SKU access carries no retrieval penalty in a cube grid | vendor claim (AutoStore's own blog, density position) |
| 4 | DNC Automation — same source as row 2, secondary figures | https://www.dnc-automation.com/asrs-vs-traditional-racking | 2026-12-09 | Drive-in/push-back density trades selectivity (LIFO access) — high-density manual racking cannot hold mixed-SKU or expiry-critical assortments; even well-designed conventional warehouses cap at ~65% utilization without VNA trade-offs | same host as row 2 (counts toward rows, not hosts) |

**De-dup:** Nearest prior artifact: `published/2026-12-02_warehouse-amr-tco-payback.md` ("Your Robot Payback Slide Is Missing Half the Cost") — it prices AMR fleet TCO (integration 20–40%, maintenance 10–15%, 40–60% capex share) and the buy/lease/RaaS curve; it does not touch storage density, ASRS position pricing, or the floor-area economics of racking vs automated storage. `2026-10-07_warehouse-pick-error-tax-payback` owns the error-rate leg; `2026-10-14_wage-floor-sets-robot-payback` owns the wage/turnover leg; `2026-10-19_four-warehouses-halve-stock` is an outcomes case, not a cost model. No published artifact in this vertical argues the density purchase. No cannibalization in the last 180 days.

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Manual racking vs ASRS: buy density when floor area, not throughput, is the constraint | 9 | 9 | 8 | 9 | 8.8 | **winner** |
| Labor volatility risk index: turnover and wage spikes bending the AMR ROI curve | 8 | 9 | 7 | 8 | 8.0 | dropped — re-argues `2026-10-14_wage-floor-sets-robot-payback` (56 days old) |
| Pick-and-pack error tax refresh | 7 | 8 | 7 | 7 | 7.2 | dropped — `2026-10-07` owns it |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=3 hosts=3 decision="sha1:735a9f5477" dedup="matched a prior artifact: 2026-12-02_warehouse-amr-tco-payba" window_days=180 checked_at=2026-12-09T19:31:56+00:00 -->
<!-- evergreen-gate:end -->
