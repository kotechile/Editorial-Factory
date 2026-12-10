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
image_path: "context/assets/illustrations/variability-stops-where-you-put-the-buffer/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_alt: "Variability Stops Where You Put The Buffer. A marked warehouse floor position holding a stacked buffer of identical palletized components"
image_caption: "Variability Stops Where You Put The Buffer: A 41% lead-time cut at 18% less stock — the win sits in buffer placement, not forecasts."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
A forecast does not stop variability. It only names it. When a planner asks where demand error turns into stockouts, overtime and rushed freight, the answer is rarely the number on top of the plan. It is the point in the parts tree where the error was allowed to travel, and the stock cushion — if any — that stood in its way.

<!-- tldr -->
The decoupling point is the last place stock is held before a customer order takes over. Place it well and swings stop there.

## At a glance

For operations leaders weighing a forecast upgrade against a placed buffer in the parts tree. Published result: lead time down 41%, stock down 18%.

<!-- tension -->

## Where the error actually stops

A planning run passes error down. Each part order inherits the forecast miss of the item above it, one layer at a time. A 10% miss at the finished line reaches a bought part weeks later, with the miss grown by every layer in between. That is why a better top-line number rarely settles the floor.

A stock cushion at one chosen point breaks the chain. The swing stops there. The signal above it stays noisy, and the supply plan below it stays calm. The demand-driven method that formalises this puts cushions on a few chosen items and lets each one create its own orders from its own sums.

The evidence comes from a study of a complex parts tree, published in the International Journal of Production Research [1]. The authors found the method "works effectively under the manufacturing conditions considered. It is found to prevent inventory stockouts and overstocks, reduce lead time by 41% and reduce stock levels by 18%." Then they added the sentence that matters most: "The success of this method; however, depends on the strategic positioning of the buffers." [1]

## How the zones size themselves

The sums are public and plain. Each cushion has three zones. The yellow zone is what you expect to use while you wait for the next order: daily usage times the wait. The red zone is the floor: usage times wait times a wait factor, padded by a swing factor [2]. In Microsoft's own worked example the floor base is 57.5, the pad 46, the floor 103.5 [2]. The green zone sets the order size: the largest of a fixed minimum, usage times the order cycle, or usage times wait times the wait factor [2].

A practitioner example walks the same sums on a real item [3]. At 8 units a day and a 14-day wait, the yellow zone is 112 [3]. The red zone comes to 84 [3]. The trigger point lands at 196 — floor plus expected use [3]. None of this is hard. Every tool on the market can compute it.

## By the numbers

- **41% shorter lead time:** the study's result under complex-parts conditions [1].
- **18% less stock:** the same run's stock result [1].
- **196 units:** the trigger point in the worked example, at 8 units a day over a 14-day wait [3].

My read is that the sums are the easy half on purpose. The zone math answers how much. The choice that pays is where.

<!-- tactical-insight -->

## Where the buffer goes

When I read a tool pitch now, I ask one thing first: which of the six tests does the target item actually pass? The placement question then has a yardstick: how long the customer will wait. If the lead time you can promise is longer than that, the market has already said no, and stock is the only thing that closes the gap. The demand-driven school names six tests for placement: customer wait time, market lead time, order visibility, external swings, stock leverage, and shielding a vital step. A cushion earns its place by passing at least one, and the wait time settles the rest.

That reframes the spending question. A sensing tool improves the label on the demand. A placed cushion changes which items the error can reach. The first is a forecast. The second is structure.

<!-- nuanced-takeaway -->

## The catch

The 41% and the 18% are one study, not a promise. The same study ties the outcome to where the cushions sit, and a cushion in the wrong place gives the reverse: stock without the speed, or a fast promise the network cannot keep. Placement also has a price — every cushion is stock that must earn its carry.

My read: the placed cushion and the static pad get confused because both look like stock. They are not the same thing. A decoupling point is not a bigger safety stock. A static pad sits under a forecast on every item at every level; a placed cushion sits on a few items that pass the tests, is resized as demand and lead times move, and creates its own orders. Items that barely pass belong back on the simple reorder side of the house — the same triage logic behind the 1.32 cut for [which SKUs deserve a target at all](/skus-fail-the-1-32-cut/).

Place the point first, then argue about the forecast. Structure is the part the next licence cannot buy back.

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
