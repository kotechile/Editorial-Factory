---
title: "Before You Buy That 5090: the Division"
vertical: workstation_compute_economics
persona: infra_engineer
kind: news
date: 2026-12-08
slug: used-5090-rent-crossover
synthesis: true
sources:
  - https://www.promptquorum.com/local-llms/local-llm-workstation-build
  - https://cloudpick.dev/h100-rental-price
  - https://localaimaster.com/blog/ai-workstation-cooling-guide
  - https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7
one_big_thing: "A used RTX 5090 sold at a median $6,000 in late November — three times MSRP — which at the cheapest H100 median on the December rental table rents roughly 2,500 GPU-hours, so the buy-versus-rent crossover has moved against casual buyers."
---

<!-- lead -->
A used Nvidia ray-tracing graphics card (RTX 5090) changed hands at a median $6,000 in November — three times its manufacturer's suggested retail price (MSRP) of $1,999 [1]. Meanwhile the December rental table prices a cloud H100 at $2.40 an hour on the cheapest mainstream median [3]. Your buy-versus-rent decision is now a division problem, and the hardware side moved because launch supply never reached shelves at the list price. Rent that card's price at the cheapest H100 median and you get roughly 2,500 hours of a graphics processing unit (GPU) — the rented or owned compute unit itself. If your box would idle most of the year at the priciest mainstream rate, renting wins on arithmetic alone.

<!-- tldr -->
## At a glance

The used RTX 5090 now sells at three times its list price, and a rented H100 costs as little as $2.40 an hour — so a workstation is priced, in effect, as 2,500 hours of rent. This piece computes where that crossover sits and who still wins owning.

<!-- tension -->
### Both sides of the spreadsheet moved

The card got expensive because Nvidia's launch allotments never reached retail in volume while demand from people running models locally kept climbing. New 5090s have not sold at MSRP in months, and the cheapest buyable partner card in early November was $3,340 at Walmart [2]. The used market followed: the tracker window that closed in late November put a median used card at $6,000, in a $5,660–$6,200 band [1]. Every channel now costs two to three times the launch number, which changes what the purchase itself means [1].

The cloud got murkier at the same time. A December rate table read from nine providers' own pricing pages put an H100 80GB anywhere from $2.34 to $4.59 an hour in the mainstream tier [3]. The same table lists Crusoe at $6.30 and CoreWeave at $8.07 — a rate that assumes an eight-GPU node, not one card [3]. A price index recorded on December 2 found identical H100 SXM silicon — Nvidia's soldered, high-wattage server-module form (SXM) — selling at $2.47, $4.39 and $4.41 from three providers [4]. The cheapest offer and the most expensive offer are the same card. What I find hard to square is that the spread, not the level, is the decision.

Divide the used-5090 median by the rental medians and the crossover span appears [1]. It runs from about 744 hours against the $8.07 node rate to about 2,500 hours at the $2.40 median [3]. That is not a number either source publishes; it is arithmetic on their own figures, and it decides your build. [Fine-Tune or Rent: The Denominator Decides Your Break-Even](/fine-tune-vs-rent-by-token/) ran the same division on per-token prices. The hardware leg hurts occasional users, because a box that idles most of the week amortizes poorly at this entry price. The rental leg hurts heavy users, because list prices move with a marketplace and no rate is a quote. The division itself is what turns two moving markets into one personal number.

## By the numbers

- **Median used price, $6,000:** the middle price paid for a used RTX 5090 in the November tracker window [1].
- **$2.40 per hour:** the Vast.ai median for an H100 80GB SXM, the cheapest mainstream rental on the December table [3].
- **1.8× spread:** the gap between the highest and lowest published rate for identical H100 SXM silicon on one day [4].

<!-- tactical-insight -->
### What the closest readers are doing

Builders in this market no longer ask "local or cloud" as one question; they split the workload first. Teams running steady daily inference are anchoring on owned silicon and paying the 2026 street price for it deliberately — the tracker that set the median also shows buyers still transacting, so some readers price the box as a fixture, not a purchase [1]. Teams with bursty workloads do the opposite: rent the identical H100 hourly and eat the spread instead of the hardware premium [3]. At the small end, the authors of PocketRL report a full fine-tune — training a ready-made 7B model with reinforcement learning on their own data — on one 5090 costing $4.71 [5]. That is the price of a single mainstream rental hour, if the card runs flat out. The workload, not the hardware, is what these readers priced first. What I watch next is whether the used-listing median holds near this level once December inventory lands, or follows the cloud medians down.

<!-- nuanced-takeaway -->
### The catch

The crossover arithmetic is honest but its inputs are not prices you can lock. The median above is a middle of sold listings in one country across twenty days, and the tracker's own publisher warns that nobody can promise which way prices move next [1]. The $2.40 rental figure is a live marketplace median, not a contract rate [3]. And an hourly rate says little about cost per token at your batch size, as the index itself shows [4]. If your fine-tune runs nightly and fits in pooled memory, the box still wins easily at these crossover rates. If it idles waiting for a spike, the same outlay buys more than two years of the cheapest rental before it earns its shelf space.

## Sources

- [1] PromptQuorum, "Local LLM PC Build 2026: Workstation, GPU, RAM, PSU, Cost" — https://www.promptquorum.com/local-llms/local-llm-workstation-build (InsiderLLM tracker, 111 US eBay sold listings, 6–25 November 2026)
- [2] LocalAIMaster, "Best PC for Local LLMs: 3 Builds" — https://localaimaster.com/blog/ai-workstation-cooling-guide (retail prices checked 2026-11-02)
- [3] CloudPick, "H100 Rental Price in December 2026" — https://cloudpick.dev/h100-rental-price (rates read from provider pricing pages, 2026-12-06)
- [4] Cloud GPU Rental Price Index, first edition — https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7 (captured 2026-12-02)
- [5] PocketRL — https://arxiv.org/abs/2611.37942 (Show HN: https://github.com/dualverse-ai/pocketrl, 2026-11-30)
