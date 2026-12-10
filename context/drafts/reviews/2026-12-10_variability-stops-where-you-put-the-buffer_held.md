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
A forecast does not stop variability. It only labels it. When a planner traces where demand error turns into stockouts, overtime and expedited freight, the culprit is almost never the number on top of the plan. It is the stretch of the bill of materials — the BOM, the layered parts list behind every finished product — that the error was allowed to travel, and whatever buffer stood in its way.

<!-- tldr -->
This is the decoupling point: the last place in the chain where stock is held before planning turns forecast-driven, and where a real customer order takes over. Place it well and demand swings stop there. Place it badly and the buffer is either dead weight or a wall in the wrong room.

## At a glance

This article is for supply-chain and planning leaders deciding where in the bill of materials to hold strategic stock. The largest published complex-BOM simulation ties demand-driven buffers to a 41% shorter lead time at 18% less stock — and the study says the win depends on buffer position, not the sizing math.

<!-- tension -->

## Where the error actually stops

Conventional material requirements planning carries error. Every component order inherits its parent's forecast error, one level at a time, all the way up the BOM. A 10% miss at the finished-goods line arrives at a bought part weeks early, with the miss multiplied by every layer in between. That is why a better top-line forecast rarely settles the floor — the error was never at the top alone.

A decoupling buffer breaks the chain. Stock held at a chosen point absorbs the swing, so the demand signal above it stays noisy while the supply plan below it stays calm. The method that formalises this — Demand-Driven MRP, or DDMRP, a planning system that puts buffers on selected items and lets each one generate its own replenishment from its own arithmetic — turns that idea into a repeatable procedure.

The evidence for the mechanism is a simulation study on a complex BOM, published in the International Journal of Production Research [1]. The authors found DDMRP "works effectively under the manufacturing conditions considered. It is found to prevent inventory stockouts and overstocks, reduce lead time by 41% and reduce stock levels by 18%." [1] Then comes the sentence that decides how you read the rest: "The success of this method; however, depends on the strategic positioning of the buffers." [1] I read that caveat twice before moving on, because it quietly demotes everything the planning-software market sells first. The headline numbers came from where the buffers sat, not from the arithmetic that sized them.

<!-- tactical-insight -->

## How the zones size themselves

The arithmetic is public and unglamorous. Each buffer has three zones. The yellow zone is the consumption you expect during the replenishment wait: average daily usage (ADU) — how many units a day the item burns — times the decoupled lead time, which is the wait for supply measured from the buffer, not from the end customer [2]. The red zone is the floor: a base of usage times lead time times a lead-time factor, padded by a variability factor [2]. In Microsoft's own worked example the red base is 57.5, the safety pad 46, the floor 103.5 [2]. The green zone sets the order size: the largest of the minimum order quantity, usage times the order cycle, or usage times lead time times the lead-time factor [2].

A practitioner example walks the same math on a real item [3]. At 8 units a day and a 14-day decoupled lead time, the yellow zone is 112 [3]. The red zone comes to 84 [3]. The reorder point lands at 196 — floor plus expected consumption [3]. None of this is hard. Every planning tool on the market can compute it, which is the point: if the sizing were the differentiator, everyone would already have the 41%.

My reading, held loosely: the arithmetic is the easy half on purpose. The zone math answers how much. The decision that pays is where.

## Where the buffer goes

The placement question has a yardstick: customer tolerance time — how long the buyer will actually wait before cancelling or going elsewhere. If the lead time you can promise is longer than that, the market has already rejected the promise, and stock is the only thing that closes the gap. The demand-driven literature names six factors for the placement decision: customer tolerance time, market potential lead time, sales order visibility horizon, external variability, inventory leverage and flexibility, and critical operation protection. A buffer earns its place by answering at least one of them, and customer tolerance time decides the rest.

That reframes the spending question. A sensing subscription improves the label on the demand. A decoupling point changes which items the demand error can reach at all. The first is a forecast; the second is structure.

## By the numbers

- **41% shorter lead time:** the simulation's result under complex-BOM conditions [1].
- **18% less stock:** the same run's inventory result [1].
- **196 units:** the reorder point in the worked example, at 8 units a day over a 14-day decoupled lead time [3].

<!-- nuanced-takeaway -->

## The catch

The 41% and the 18% are one simulation, not a guarantee. The same study ties the outcome to where the buffers sit, and a buffer in the wrong place delivers the opposite: stock without the lead-time gain, or a fast promise the network cannot keep. Placement also has a cost — every buffer is inventory investment that must earn its carry. The sizing arithmetic makes the buffer honest, but the six factors make it useful.

There is a second trap. A decoupling point is not a bigger safety stock. A static cushion sits under a forecast on every item at every level; a decoupling buffer is placed on a few items that qualify, resized as demand and lead times move, and it generates its own orders. Items that barely clear the placement tests belong back on the reorder-point side of the house — the same triage logic behind the 1.32 cut for [which stock-keeping units (SKUs) — one product line, counted individually — deserve a target at all](/skus-fail-the-1-32-cut/).

What I am watching is the placement meeting, not the forecast review: whether the six factors get argued item by item or waved through. Place the point first, then argue about the forecast. Structure is the part the next software licence cannot buy back.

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
