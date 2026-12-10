# Evergreen Brief: demand_sensing_advanced_sop — 2026-12-10
**Archetype:** evergreen
**Vertical:** demand_sensing_advanced_sop
**Persona:** ops_leader
**Decision the reader is facing:** Where to place the decoupling buffers in the bill of materials and the network — which items get a strategic stock position that stops variability from propagating upstream — so the promised lead-time and inventory gains are earned by position, not by buying another forecasting tool. This decision bites every planning cycle and every new-product BOM.
**Durability:** The decoupling-point mechanism is structural: it is decided by BOM topology, customer tolerance time and lead-time variance, not by a news cycle. The buffer-zone arithmetic (yellow = ADU × decoupled lead time) is ERP math as of the Dynamics 365 documentation current at retrieval, 2026-12-10; the DDMRP simulation figures are as of the studies' publication (Velasco Acosta et al., International Journal of Production Research, 2020) and remain the largest published simulation evidence on this beat.
**De-dup:** `2026-11-26_your-mape-gain-80-buys-nothing` is this vertical's nearest prior evergreen artifact: it priced a point of forecast accuracy against carrying cost and found most accuracy gains buy nothing. This brief differs: it does not price accuracy — it argues the planning decision is where in the BOM variability stops, settled by buffer position (the six DDMRP positioning factors, customer tolerance time as yardstick) and zone arithmetic, not by the forecast at all. Cross-vertical check: `grep -ril "decoupling" published/` named `2026-10-21_agent-fleet-two-meters` and `2026-11-12_idle-host-starved-tools-11-trap` — both AI-agent infrastructure pieces; no supply-chain decoupling-point artifact exists anywhere in `published/`. Checked and dropped as a duplicate: nothing.
**Thesis:** Variability stops where you put a decoupling buffer, not where your tool points: strategically positioned decoupled buffers are the one planning intervention with published double-digit gains on both sides of the trade (41% shorter lead time at 18% less stock in the largest BOM simulation), and the position is set by customer tolerance time and the six DDMRP factors — so the reader should place the point before funding any accuracy upgrade.

**Lead:** The vertical's own `primary_angles` leave one uncovered lane — ERP decoupling patterns — which is also the persona's first `wants` item in `context/personas.json` ("ERP decoupling patterns, working capital / MEIO math"). Every prior brief in the last 180 days covered accuracy pricing (2026-11-26), batch windows (2026-11-12), record accuracy (2026-10-22), demand-pattern grids (2026-10-29) and promo shocks (2026-12-03).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | International Journal of Production Research (Velasco Acosta et al., "Applicability of Demand-Driven MRP in a complex manufacturing environment", vol. 58) — abstract via RePEc | https://ideas.repec.org/a/taf/tprsxx/v58y2020i14p4233-4245.html | 2026-12-10 | 41% lead-time reduction and 18% stock-level reduction from DDMRP buffers under complex-BOM conditions, with success dependent on strategic buffer positioning | measured |
| 2 | Microsoft Learn — Dynamics 365 Supply Chain Management, "Buffer profile and levels" (DDMRP zone equations with worked example) | https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels | 2026-12-10 | 57.5 — Red base = ADU × Decoupled lead time × Lead time factor in the documentation's own worked example, with red safety 46 and red zone 103.5 | vendor claim |
| 3 | D365Tour — DDMRP buffer level worked example (SF1 product) | http://d365tour.com/en/microsoft-dynamics-d365o/master-planning-d365fo/ddmrp-buffer-level | 2026-12-10 | 196 — the reorder point of the worked example (red zone 84 + yellow zone 112 = ADU 8 × decoupled lead time 14), against green zone = max(0, 0, 56) | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Decoupling-point placement: where variability stops, decided by customer tolerance time and the six DDMRP factors, sized by zone arithmetic | 9 | 9 | 8 | 8 | 8.6 | **winner** |
| ERP-native planning vs specialized S&OP point solutions TCO | 8 | 8 | 5 | 7 | 7.2 | dropped — primary integration-tax figures remain vendor marketing (re-dropped from 2026-11-26 brief) |
| Promo-shock sandbox simulation before campaign launch | 8 | 6 | 4 | 7 | 6.3 | dropped — mechanism covered by 2026-10-29 promo-spike article; fresh anchors vendor-only |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:8a66a4ddfb" dedup="matched a prior artifact: 2026-11-26_your-mape-gain-80-buys-" window_days=180 checked_at=2026-12-10T20:02:26+00:00 -->
<!-- evergreen-gate:end -->
