# Evergreen Brief: sales_order_service_level_otif — 2026-12-07
**Archetype:** evergreen
**Vertical:** sales_order_service_level_otif
**Persona:** ops_leader
**Decision the reader is facing:** When a hot order arrives and stock is short, who consumes it — which customer class may reach into the reserved buffer, and at what split-shipment break-even you stop holding for complete and ship two boxes. This bites on every scarce-SKU day and every multi-line order you promise this quarter.
**Durability:** ATP allocation and hold-vs-split mechanics do not expire: the reservation arithmetic (on-hand minus committed minus protected buffer) is the same in 12 months. Figures dated: per-pick 3PL fees as of 2025-12 (Fit Small Business rate data), split-cost ranges as of 2025-2026 vendor analyses; the break-even rule itself is arithmetic, not a date.
**De-dup:** Nearest prior artifact in this vertical is 2026-11-23_your-otif-never-sees-the-pick.md (line fill vs order fill compounding). Corpus grep for "split ship" / "available-to-promise" / "ATP allocation" across published/ and recon_proposals/ returns zero hits — the reservation and hold-vs-split mechanism is un-argued anywhere; this article is not a re-argue.
**Thesis:** Your promised service level is set by allocation rules, not by inventory — a pull-based ATP that lets today's cheap order consume the buffer silently hands the scarce unit away from the customer class that pays for it, and the fix is a named reservation policy plus an explicit split-shipment break-even, because a split costs $6–$18 per occurrence (and 30–73% more on the freight line) while a promise missed on a tier-1 account costs renewals.

**Lead:** The vertical's own primary_angles list (context/verticals.json): "ATP and CTP allocation rules, tier-1 safety-stock reservation and split-shipment break-even" — the one angle in this vertical never published, confirmed un-argued by a whole-corpus grep.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Nventory — Split Shipment Reduction Playbook | https://nventory.io/blog/split-shipment-reduction-playbook | 2026-12-07 | A split shipment typically costs $6–$18 more than a single shipment; a split rate above 15% warrants investigation | vendor claim |
| 2 | Racklify — Financial Overhead: The True Cost of Inventory Splitting | https://racklify.com/encyclopedia/financial-overhead-the-true-cost-of-inventory-splitting | 2026-12-07 | Two 2-lb parcels cost $19.00 vs $11.00 consolidated — ~73% more on the outbound shipping component | measured |
| 3 | FLEX. Logistique — Split Shipments Increase Fulfillment Costs | https://flexlogistique.fr/split-shipments-how-they-increase-fulfillment-costs | 2026-12-07 | Splitting a lightweight shipment raises the final freight bill by 30% to 50% | vendor claim |
| 4 | GetTransport — Split-Shipment Strategies for E-commerce Logistics | https://gettransport.com/articles/managing-split-shipments-ecommerce-logistics | 2026-12-07 | Split-shipment rates commonly run 10–40% of multi-item orders | vendor claim |
| 5 | Fit Small Business — Red Stag Fulfillment Review (3PL rate data) | https://fitsmallbusiness.com/red-stag-fulfillment-review | 2026-12-07 | Pick and pack $1.80–$2.25 for the first item plus $0.32 per additional item (billed per shipment, not per order) | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| ATP allocation & tier-1 reservation + split-shipment break-even | 9 | 9 | 7 | 8 | 8.4 | **winner** |
| Touchless order rate & per-touch cost of manual exceptions | 7 | 8 | 6 | 7 | 7.1 | dropped — overlaps the 2026-10-19 exception-cost thesis (same mechanism: wage × handle time) |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=5 fetched=5 sources=5 hosts=5 decision="sha1:0b33408dee" dedup="matched a prior artifact: 2026-11-23_your-otif-never-sees-th" window_days=180 checked_at=2026-12-07T20:04:18+00:00 -->
<!-- evergreen-gate:end -->
