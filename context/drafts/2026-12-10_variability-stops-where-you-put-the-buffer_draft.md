---
title: "Variability Stops Where You Put the Buffer"
vertical: demand_sensing_advanced_sop
kind: evergreen
archetype: evergreen
evergreen: true
persona: ops_leader
one_big_thing: "Demand variability does not stop at a better forecast; it stops at a decoupling buffer placed deliberately in the bill of materials — the largest published complex-BOM simulation shows a 41% shorter lead time at 18% less stock, and it says the win depends on where the buffers sit, not on the zone arithmetic that sizes them — so the position decision, set by customer tolerance time and the six demand-driven factors, comes before any forecast-accuracy spend."
date: 2026-12-10
slug: variability-stops-where-you-put-the-buffer
meta_title: "Variability Stops Where You Put the Buffer"
meta_title_source: "derived_from_title"
meta_description: "A decoupling buffer stops demand error from travelling up the bill of materials. The published simulation result is 41% shorter lead time at 18% less stock — and the win depends on position, not the sizing math."
meta_description_source: "derived_from_lead"
---

<!-- lead -->
A forecast does not stop variability. It only labels it. When a planner looks at where demand error becomes stockouts, overtime and expedited freight, the answer is almost never the number on top of the plan. It is the point in the bill of materials where the error was allowed to travel, and the buffer — if any — that stood in its way.

<!-- tldr -->
This is the decoupling point: the last place in the chain where stock is held before the plan turns forecast-driven, and the place where a customer order takes over. Place it well and demand swings stop there. Place it badly and the buffer is either dead weight or a wall in the wrong room.

## At a glance

- **The shift:** variability stops at a placed buffer, not at a better forecast.
- **The number:** 41% shorter lead time and 18% less stock in the largest published complex-BOM simulation.
- **The catch:** the same study warns the win depends on the strategic positioning of the buffers.

<!-- tension -->

## Where the error actually stops

Conventional MRP carries error. Every component order inherits its parent's forecast error, one level at a time, all the way up the bill of materials. A 10% miss at the finished-goods line arrives at a bought part weeks early with the miss multiplied by every layer in between. That is why a better top-line forecast rarely settles the floor.

A decoupling buffer breaks the chain. Stock held at a chosen point absorbs the swing, so the demand signal above it stays noisy and the supply plan below it stays calm. The demand-driven method that formalises this — often called DDMRP — puts buffers on selected items and lets each one generate its own replenishment from its own arithmetic.

The evidence for the mechanism is a simulation study on a complex bill of materials, published in the International Journal of Production Research [1]. The authors found DDMRP "works effectively under the manufacturing conditions considered. It is found to prevent inventory stockouts and overstocks, reduce lead time by 41% and reduce stock levels by 18%." [1] Then they added the sentence that matters most: "The success of this method; however, depends on the strategic positioning of the buffers." [1]

## By the numbers

- **41% shorter lead time:** the simulation's result under complex-BOM conditions [1].
- **18% less stock:** the same run's inventory result [1].
- **196 units:** the reorder point in a worked example, at 8 units a day over a 14-day decoupled lead time [3].

<!-- tactical-insight -->

## How the zones size themselves

The arithmetic is public and unglamorous. Each buffer has three zones. The yellow zone is the consumption you expect during the replenishment wait: average daily usage times the decoupled lead time [2]. The red zone is the floor: a base of usage times lead time times a lead-time factor, padded by a variability factor [2]. In Microsoft's own worked example the red base is 57.5, the safety pad 46, the floor 103.5 [2]. The green zone sets the order size: the largest of the minimum order quantity, usage times the order cycle, or usage times lead time times the lead-time factor [2].

A practitioner example walks the same math on a real item [3]. At 8 units a day and a 14-day decoupled lead time, the yellow zone is 112 [3]. The red zone comes to 84 [3]. The reorder point lands at 196 — floor plus expected consumption [3]. None of this is hard. Every planning tool on the market can compute it.

My read is that the arithmetic is the easy half on purpose. The zone math answers how much. The decision that pays is where.

## Where the buffer goes

The placement question has a yardstick: customer tolerance time. If the lead time you can promise is longer than your customer will wait, the market has already rejected the promise, and stock is the only thing that closes the gap. The demand-driven literature names six factors for the placement decision: customer tolerance time, market potential lead time, sales order visibility horizon, external variability, inventory leverage and flexibility, and critical operation protection. A buffer earns its place by answering at least one of them, and customer tolerance time decides the rest.

That reframes the spending question. A sensing subscription improves the label on the demand. A decoupling point changes which items the demand error can reach. The first is a forecast; the second is structure.

<!-- nuanced-takeaway -->

## The catch

The 41% and the 18% are one simulation, not a guarantee. The same study ties the outcome to where the buffers sit, and a buffer in the wrong place delivers the opposite: stock without the lead-time gain, or a fast promise the network cannot keep. Placement also has a cost — every buffer is inventory investment that must earn its carry. The sizing arithmetic makes the buffer honest, but the six factors make it useful.

There is a second trap. A decoupling point is not a bigger safety stock. A static cushion sits under a forecast on every item at every level; a decoupling buffer is placed on a few items that qualify, resized as demand and lead times move, and it generates its own orders. Items that barely clear the placement tests belong back on the reorder-point side of the house — the same triage logic behind the 1.32 cut for [which SKUs deserve a target at all](/skus-fail-the-1-32-cut/).

Place the point first, then argue about the forecast. Structure is the part the next software licence cannot buy back.

<!-- internal-links -->

## Related reading

- [Batch Runs Cap What Sensing Buys](/your-sensing-tool-lands-once-a-day/) — the clock a sensing tool actually runs on
- [Forecast Accuracy: A 32% Boost Will Not Stop El Niño](/forecast-accuracy-is-not-shock-protection/) — what accuracy cannot do
- [Promo Spike Planning: Your Spike Multiplies 427× Upstream](/promo-spike-multiplies-upstream/) — how swings travel the chain when nothing stops them

<!-- internal-links -->

## Sources

- [1] Bojana Velasco Acosta et al., "Applicability of Demand-Driven MRP in a complex manufacturing environment", International Journal of Production Research, vol. 58, 2020 — abstract record: https://ideas.repec.org/a/taf/tprsxx/v58y2020i14p4233-4245.html
- [2] Microsoft Learn, "Buffer profile and levels — Demand-driven material requirements planning (DDMRP)", Dynamics 365 Supply Chain Management — https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/ddmrp-buffer-profile-and-levels
- [3] D365Tour, "DDMRP buffer level" (worked example) — http://d365tour.com/en/microsoft-dynamics-d365o/master-planning-d365fo/ddmrp-buffer-level
