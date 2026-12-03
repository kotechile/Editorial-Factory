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
---

<!-- lead -->
# Promo Spike Planning: Your Spike Multiplies 427× Upstream

One demand spike does not stay one demand. A team studying chip supply chains ran the numbers and got 427. That is how much more the order variance grows by the time it reaches the factory, averaged over 1,000 runs of a four-tier chain [1]. Stores tell the same story from the other end. After the Memorial Day and July Fourth sales, on-shelf availability fell by as much as 50 points [2]. So the sign-off question at your sales and operations planning cycle (S&OP) is not "find a better lift number." It is three sizes: how much to build ahead, how much surge capacity to reserve, and how much of the surge to pass up the chain. All three lock with the quarter.

<!-- tldr -->
## At a glance

This is promo spike planning for the operations leader. A promo surge swells the order stream as it moves up the chain and empties shelves at the till. Size the build-ahead and the reserve against those two costs, not against a forecast accuracy point.

<!-- tension -->
## The big picture:

The sequence repeats every quarter. Weeks out, the demand-sensing model sets a lift estimate. The S&OP meeting signs a build-ahead target against it. Then the spike lands. Retail lifts, but stores cannot restock fast enough, and promos are where this hurts most. Worldwide fast-moving consumer goods (FMCG) runs about 8% out of stock, which costs retailers about 4% of sales [3]. On promoted items the gap is wider: Efficient Consumer Response Europe (ECR) measured 9–11% out of stock [3].

The rest of the chain then re-decides the residue. Each tier sizes its own order on the shocked demand and passes a larger swing upward. Three tiers of tripling make 81. The measured chip-chain figure lands at 427 [1]. That is why a promo spike is a chain event, not a demand-line event. A build-ahead sized from the lift estimate alone hands every tier above you a problem it will grow.

## By the numbers

- **427× order swing:** The measured mean across 1,000 runs on a four-tier chip chain [1].
- **81× from four tiers of 3:** Dampening one tier pays off four times over [1].
- **9–11% out of stock:** ECR Europe's rate on promoted items, above the ~8% baseline [3].

<!-- tactical-insight -->
## How I would split the reservation:

Here I run two reservations, in order. **1. Stock.** Size the build-ahead against the stock-out rate you see on your own promoted categories, not the chain average. Size it too against what the shelf can hold — that shelf limit is why availability fell 50 points after the July sales, and why no better forecast could have held it [2]. **2. Capacity.** Buy overtime, expedited freight and supplier flex for the tail of the spike, where an uncovered tier costs 81 or more downstream of it [1]. Around both, teams damp the order stream that passes up the chain, so each tier has less swing to grow [1].

<!-- nuanced-takeaway -->
## The catch:

In my view, the 427 figure is a map, not a promise. It is a simulation on a chip chain, and your own multiplier depends on your lead times, review periods and tier count. Count your tiers, read the per-tier factor from your own order history, and re-size when either changes. The second limit is cash. Build-ahead is borrowed working capital, and a promo lends units from nearby weeks — so a build funded from that loan books the spike twice. The number to watch next is your own promoted sell-through against the lift the model quoted last time. [Forecast accuracy is not shock protection](/forecast-accuracy-is-not-shock-protection/) — the buffer that matters during a spike comes from the reservation decision, not the metric.

## Sources

- [1] Deepbullwhip: An Open-Source Simulation and Benchmarking for Multi-Echelon Bullwhip Analyses — https://arxiv.org/html/2604.13478
- [2] SPS Commerce, "Measuring On-Shelf Availability" (reporting Quri retail measurement data) — https://www.spscommerce.com/community/articles/measuring-on-shelf-availability/
- [3] CPG Scout, "On-Shelf Availability & Out-of-Stocks" (reporting the GMA/FMI/NACDS and ECR Europe studies) — https://www.cpgscout.ai/blog/on-shelf-availability

<!-- internal-links -->
