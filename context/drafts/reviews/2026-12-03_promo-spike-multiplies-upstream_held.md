---
vertical: demand_sensing_advanced_sop
persona: ops_leader
kind: evergreen
archetype: evergreen
evergreen: true
date: 2026-12-03
slug: promo-spike-multiplies-upstream
title: "Promo Spike Planning: Your Promo Spike Multiplies 427× Upstream"
meta_title: "Your Promo Spike Multiplies 427× Upstream"
meta_description: "A four-echelon simulation measured 427× order amplification behind one demand spike. Size the pre-build at S&OP sign-off against the shelf burn, not the forecast's MAPE."
primary_keyword: "promo spike planning"
sources:
  - https://arxiv.org/html/2604.13478
  - https://www.spscommerce.com/community/articles/measuring-on-shelf-availability/
  - https://www.cpgscout.ai/blog/on-shelf-availability
---

<!-- lead -->
# Your Promo Spike Multiplies 427× Upstream

A demand spike is not one number moving. Simulation work on tiered supply chains measured a 427× rise in order variance behind a single demand pattern on a four-echelon chip chain — the Monte Carlo mean across 1,000 paths [1]. An echelon is one tier of that chain: your store's supplier, its supplier, and so on toward the factory. The same event burns the shelf, too. On-shelf availability — the share of items actually on the shelf to buy — fell by up to 50 percentage points just after Memorial Day and Fourth of July promos in retail measurement data [2]. So the decision your planning cycle owns is not "get a better lift number." It is how much stock to pre-build, how much surge capacity to reserve, and how much of the surge to let pass upstream before the quarter locks.

<!-- tldr -->
## At a glance

This is promo spike planning for the operations leader: how a promotional surge multiplies order variance as it travels upstream while it empties the shelf, and how to size the pre-build and surge reservation against those two costs instead of a forecast accuracy delta.

<!-- tension -->
## The sequence that turns one promo into a chain event

The beat runs the same way every time, so I will walk it once, in order. Weeks out, the demand-sensing model estimates the promo lift, and the sales and operations planning meeting signs a pre-build target against that estimate. Then the spike lands. Retail lifts, but the shelf cannot hold the speed — empty shelves concentrate on promos, with worldwide fast-moving consumer goods out of stock around 8% of the time, at a cost of about 4% of retailer sales [3]. A European retail study measured promoted items higher still, at 9–11% out of stock [3]. Meanwhile, each tier upstream re-orders against the shock it just saw. A replenishment order sized on the spiked demand passes its own gain to the tier above, where a factor of 3 per echelon compounds to 81 across four [1]. The measured chip-chain figure lands at 427× [1]. That compounding is what makes a promo spike a chain event, not a demand-line event — and why the planner who sizes the pre-build from the lift estimate alone hands the rest of the chain a problem it will multiply.

## By the numbers

- **427× cumulative amplification:** the Monte Carlo mean order-variance gain across 1,000 simulated paths on a four-echelon chip chain [1].
- **81× from four tiers:** each echelon tripling order variance compounds as 3 to the fourth power [1].
- **9–11% out of stock:** the measured rate on promoted items, against a roughly 8% worldwide baseline [3].

<!-- tactical-insight -->
## The two reservations to size before sign-off

The teams closest to this problem treat the spike as two separate reservations, not one.

1. **Stock.** Because empty shelves concentrate on promoted items [3], the pre-build is sized against the out-of-stock rate you observe on your own categories — not the chain average — and against how much lift the shelf fixture can physically present. That store constraint, not a forecast miss, is why availability fell 50 percentage points after the July promos [2].

2. **Capacity.** Overtime, expedited freight and supplier flex, bought for the tail of the spike, where the math says an under-reserved tier costs 81× or more downstream of it [1].

Practitioners also damp what passes upstream: smoothing the order stream the spike generates, so a three-per-tier multiplier has less to multiply. And before letting the model set the pre-build number, they test its promo lift against the last promo's actual sell-through. My own reading, held loosely: the second check matters more than the first, because the same model that inflates the lift estimate is the one you are about to fund.

<!-- nuanced-takeaway -->
## The catch

The honest limit of the amplification arithmetic is that 427× is a simulation result on a chip chain, not your network. The multiplier your chain produces depends on its lead times, its review periods and how many tiers sit between you and the factory. So the defensible use is the shape, not the number: count your echelons, apply the per-tier factor you observe in your own order history, and re-size the reservation when either changes. The other limit is that a pre-build is borrowed working capital. A promo lends units from nearby weeks, and a pre-build funded from that loan books the spike twice. What I am watching next is whether teams that damp the order stream upstream actually hold their availability through the next holiday window — the 9–11% figure says most still will not. [Forecast accuracy is not shock protection](/forecast-accuracy-is-not-shock-protection/) — the buffer that matters during a spike is sized from the decision, not from the metric.

## Sources

- [1] Deepbullwhip: An Open-Source Simulation and Benchmarking for Multi-Echelon Bullwhip Analyses — https://arxiv.org/html/2604.13478
- [2] SPS Commerce, "Measuring On-Shelf Availability" (reporting Quri retail measurement data) — https://www.spscommerce.com/community/articles/measuring-on-shelf-availability/
- [3] CPG Scout, "On-Shelf Availability & Out-of-Stocks" (reporting the GMA/FMI/NACDS and ECR Europe studies) — https://www.cpgscout.ai/blog/on-shelf-availability

<!-- internal-links -->
