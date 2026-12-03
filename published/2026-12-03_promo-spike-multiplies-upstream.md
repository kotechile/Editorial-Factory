---
vertical: demand_sensing_advanced_sop
persona: ops_leader
kind: evergreen
archetype: evergreen
evergreen: true
date: 2026-12-03
slug: promo-spike-multiplies-upstream
title: "Promo Spike Planning: Your Spike Multiplies 427× Upstream"
meta_title: "Promo Spike Planning: Your Spike Multiplies 427× Upstream"
meta_description: "A four-tier simulation measured 427× order amplification behind one demand spike. Size the pre-build at sales and operations planning sign-off against shelf burn, not forecast MAPE."
primary_keyword: "promo spike planning"
sources:
  - https://arxiv.org/html/2604.13478
  - https://www.spscommerce.com/community/articles/measuring-on-shelf-availability/
  - https://www.cpgscout.ai/blog/on-shelf-availability
image_path: "context/assets/illustrations/promo-spike-multiplies-upstream/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_alt: "One Promo Spike, 427X Upstream. Stacked container tiers multiplying into a towering wall behind one small container stack at a sunlit"
image_caption: "One Promo Spike, 427X Upstream: One spike never stays one — size the pre-build against shelf burn, not forecast MAPE."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
# Promo Spike Planning: Your Spike Multiplies 427× Upstream

One demand spike never stays one demand. A team studying chip supply chains ran the numbers and got 427. That is how much more the order variance grows by the time it reaches the factory, averaged over 1,000 runs of a four-tier chain [1]. Stores tell the same story from the other end of the chain. After the Memorial Day and July Fourth sales, on-shelf availability fell by as much as 50 points [2]. So the question at your sales and operations planning (S&OP) sign-off is not "find a better lift number." It is three sizes: how much to build ahead, how much surge capacity to reserve, and how much of the surge to pass up the chain. All three lock with the quarter.

<!-- tldr -->
## At a glance

This is promo spike planning for the operations leader. A promotional surge swells the order stream as it travels up the chain and empties shelves at the store. Size the build-ahead and the capacity reserve against those two costs, not against a forecast accuracy point.

<!-- tension -->
## The big picture:

The sequence repeats every quarter. Weeks out, the demand-sensing model sets a lift estimate. The S&OP meeting signs a build-ahead target against it. Then the spike lands. Retail lifts, but the stores cannot restock fast enough, and promotions are where this bites hardest. Worldwide, fast-moving consumer goods (FMCG) — packaged goods that turn over quickly on the shelf — run about 8% out of stock, which costs retailers about 4% of sales [3]. On promoted items the gap is wider: Efficient Consumer Response Europe (ECR), a retail-industry research body, measured 9–11% out of stock [3].

The rest of the chain then re-decides what is left. Each tier sizes its own order on the shocked demand it sees, adds a safety margin, and passes a larger swing upward. The next tier does the same, and the swing compounds like a rumor retold at every stop: three tiers of tripling make 81 [1]. The measured chip-chain figure, with one more tier, lands at 427 [1]. I read that number twice before it registered, because it means the factory is planning for a storm four hundred times wilder than the one your shopper walked past. That is why a promo spike is a chain event, not a demand-line event. A build-ahead sized from the lift estimate alone hands every tier above you a problem it will grow.

## By the numbers

- **427× order swing:** the measured mean across 1,000 runs on a four-tier chip chain [1].
- **81× upstream:** The compounding swing when every tier triples its order to cover the one below [1].
- **9–11% out of stock:** ECR Europe's rate on promoted items, against the ~8% baseline [3].

<!-- tactical-insight -->
## How I would split the reservation:

Two reservations, in order. **1. Stock.** Size the build-ahead against the out-of-stock rate on your own promoted categories, not the chain average. Size it also against what the shelf can physically hold — the 50-point drop after the July sales happened because stores could not restock fast enough during the promotion, so a better forecast would not have held the shelf [2]. **2. Capacity.** Buy overtime, expedited freight and supplier flex for the tail of the spike, where one uncovered tier leaves 81 or more of amplified swing downstream of it [1]. Around both, damp the order stream you pass up the chain, so each tier above you has less swing to grow. My own order would put the first dollar into damping, because it is the only one of the three that makes every tier cheaper rather than one shelf safer.

<!-- nuanced-takeaway -->
## The catch:

My reading, held loosely: the 427 figure is a map, not a promise. It comes from a simulation on a chip chain, and your multiplier depends on your lead times, your review periods and your tier count. Count your tiers, read the per-tier factor from your own order history, and re-size when either changes. The second limit is cash. A build-ahead is borrowed working capital, and under pull-forward accounting — the promo mechanics where a sale lends units from nearby weeks — a build funded from that loan books the spike twice. The number I am watching next is your own promoted sell-through against the lift the model quoted last time. [Forecast accuracy is not shock protection](/forecast-accuracy-is-not-shock-protection/) — the buffer that matters during a spike comes from the reservation decision, not the metric.

## Sources

- [1] Deepbullwhip: An Open-Source Simulation and Benchmarking for Multi-Echelon Bullwhip Analyses — https://arxiv.org/html/2604.13478
- [2] SPS Commerce, "Measuring On-Shelf Availability" (reporting Quri retail measurement data) — https://www.spscommerce.com/community/articles/measuring-on-shelf-availability/
- [3] CPG Scout, "On-Shelf Availability & Out-of-Stocks" (reporting the GMA/FMI/NACDS and ECR Europe studies) — https://www.cpgscout.ai/blog/on-shelf-availability

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Demand Sensing Payback Stops at Your Diesel Bill" -> /demand-sensing-roi-diesel-bill/ [same site (aichieve.net); same category; topical overlap: demand, planning] Link "Demand Sensing Payback Stops at Your Diesel Bill" in the section where the article touches demand, planning. -->
<!-- internal-link hint: "Stop Blaming Demand Planning for Stockouts" -> /stop-blaming-demand-planning-for-stockouts/ [same site (aichieve.net); same category; topical overlap: demand, planning] Link "Stop Blaming Demand Planning for Stockouts" in the section where the article touches demand, planning. -->
<!-- internal-link hint: "Batch Runs Cap What Sensing Buys" -> /your-sensing-tool-lands-once-a-day/ [same site (aichieve.net); same category; topical overlap: planning] Link "Batch Runs Cap What Sensing Buys" in the section where the article touches planning. -->
## Related reading

- [Demand Sensing Payback Stops at Your Diesel Bill](/demand-sensing-roi-diesel-bill/) — more on Supply Chain & Operations
- [Stop Blaming Demand Planning for Stockouts](/stop-blaming-demand-planning-for-stockouts/) — more on Supply Chain & Operations
- [Batch Runs Cap What Sensing Buys](/your-sensing-tool-lands-once-a-day/) — more on Supply Chain & Operations
<!-- internal-links:end -->
