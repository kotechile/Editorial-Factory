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
meta_title: "Before You Buy That 5090: the Division"
meta_title_source: "derived_from_title"
meta_description: "A used Nvidia ray-tracing graphics card (RTX 5090) sold at a median $6,000 in November — three times its manufacturer's suggested retail price (MSRP) of…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/used-5090-rent-crossover/featured.jpg"
image_style: "cinematic_still"
image_model: "flux"
image_alt: "The $6,000 Used 5090 Tilts Buy-Versus-Rent. A high-end graphics card on a workbench beside a rack row of GPU servers, buy versus rent"
image_caption: "The $6,000 Used 5090 Tilts Buy-Versus-Rent: The card's price rents 2,500 H100 hours — if your box idles, the cloud wins."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
A used Nvidia ray-tracing graphics card (RTX 5090) sold at a median $6,000 in November — three times its manufacturer's suggested retail price (MSRP) of $1,999 [1]. Meanwhile the December rental table prices a cloud H100 at $2.40 an hour on the cheapest mainstream median [3]. That pair of figures turns the buy-versus-rent decision into a division problem, and the hardware leg moved this month because the list-priced card stopped being buyable. Rent that card's price at the cheapest H100 median and you get roughly 2,500 hours of a graphics processing unit (GPU) — the rented or owned compute unit itself. If your box would idle most of the year, renting wins on arithmetic alone.

<!-- tldr -->
## At a glance

A used RTX 5090 now sells at three times its list price, while a rented H100 costs as little as $2.40 an hour — so the workstation is priced, in effect, as 2,500 hours of cloud rent. This piece computes where that crossover sits and who still wins owning.

<!-- tension -->
## The big picture:

Both legs of the classic build-versus-rent table shifted within one month, so the timeline matters. Retail prices were checked on November 2, the used-card tracker window ran November 6 to November 25, the cloud price index was captured on December 2, and the rental table was read from provider pages on December 6.

The card got expensive first. New 5090s have not sold at MSRP in months, and the cheapest buyable partner card in early November was $3,340 at Walmart [2]. The used market followed: the tracker window that closed in late November put a median used card at $6,000, in a $5,660–$6,200 band [1]. Every channel now costs two to three times the launch number, which changes what the purchase itself means.

The cloud got murkier at the same time. A December rate table read from nine providers' own pricing pages put an H100 80GB anywhere from $2.34 to $4.59 an hour in the mainstream tier [3]. The same table lists Crusoe at $6.30 and CoreWeave at $8.07 — a rate that assumes an eight-GPU node, not one card [3]. A price index recorded on December 2 found identical H100 SXM silicon — Nvidia's soldered, high-wattage server-module form (SXM) — selling at $2.47, $4.39 and $4.41 from three providers [4]. The cheapest offer and the most expensive offer are the same card.

Divide the used-5090 median by the rental medians and the crossover span appears [1]. The span runs from about 744 hours at the $8.07 node rate to about 2,500 hours at the $2.40 median [3]. Neither source publishes that number; it is arithmetic on their own figures, and it decides your build — the same division [Fine-Tune or Rent: The Denominator Decides Your Break-Even](/fine-tune-vs-rent-by-token/) ran on per-token prices. I read both tables twice before accepting that the spread, not the level, is the decision: where you rent moves the crossover more than any hardware choice does. The hardware leg hurts occasional users, because a box that idles most of the week amortizes badly at this entry price. The rental leg hurts heavy users, because marketplace rates move and no rate is a contract.

## By the numbers

- **Median used price, $6,000:** the middle price paid for a used RTX 5090 in the November tracker window [1].
- **$2.40 per hour:** the Vast.ai median for an H100 80GB SXM, the cheapest mainstream rental on the December table [3].
- **1.8× spread:** the gap between the highest and lowest published rate for identical H100 SXM silicon on one day [4].

<!-- tactical-insight -->
## What I'd watch:

Builders closest to this market no longer ask "local or cloud" as one question; they split the workload first. Teams running steady daily inference are anchoring on owned silicon and paying the 2026 street price deliberately — the tracker that set the median also shows buyers still transacting, so some readers price the box as a fixture, not a purchase [1]. Teams with bursty workloads do the opposite: they rent the identical H100 hourly and eat the spread instead of the hardware premium [3]. At the small end, the authors of PocketRL report a full fine-tune — training a ready-made 7B model with reinforcement learning on their own data — on one 5090 costing $4.71 [5]. My own comparison, not theirs: that is the price of a single mainstream rental hour, if the card runs flat out. The workload, not the hardware, is what these readers priced first. What I am watching next is whether the used-listing median holds near this level once December inventory lands, or follows the cloud medians down.

<!-- nuanced-takeaway -->
## The catch

What I do not trust is how these two numbers behave: they read like prices, and they move like weather. The math is honest, but neither input is a price you can lock. The median above is the middle of what sold across twenty days in one country, and its own publisher warns that nobody can promise which way prices move next [1]. The $2.40 rental figure is a live marketplace median, not a contract rate [3]. An hourly rate also hides what a token really costs you at your batch size [4]. If your fine-tune runs nightly and fits in the card's memory, the box still wins easily at these crossover rates. If it idles waiting for a spike, the same outlay buys more than two years of the cheapest rental before it earns its shelf space.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your 32GB Card, Gone" -> /your-32gb-card-gone/ [same site (aichieve.net); same category; topical overlap: card, graphics, nvidia] Link "Your 32GB Card, Gone" in the section where the article touches card, graphics, nvidia. -->
<!-- internal-link hint: "19 Minutes: Your Spot Discount's Real Bill" -> /19-minutes-your-spots-real-bill/ [same site (aichieve.net); same category; topical overlap: card, price] Link "19 Minutes: Your Spot Discount's Real Bill" in the section where the article touches card, price. -->
<!-- internal-link hint: "2,000 Fine-Tunes Cost You 5.5% Throughput" -> /2000-fine-tunes-one-card-55-throughput/ [same site (aichieve.net); same category; topical overlap: card, graphics] Link "2,000 Fine-Tunes Cost You 5.5% Throughput" in the section where the article touches card, graphics. -->
## Related reading

- [Your 32GB Card, Gone](/your-32gb-card-gone/) — more on Major Purchases & Assets
- [19 Minutes: Your Spot Discount's Real Bill](/19-minutes-your-spots-real-bill/) — more on Major Purchases & Assets
- [2,000 Fine-Tunes Cost You 5.5% Throughput](/2000-fine-tunes-one-card-55-throughput/) — more on Major Purchases & Assets
<!-- internal-links:end -->

## Sources

- [1] PromptQuorum, "Local LLM PC Build 2026: Workstation, GPU, RAM, PSU, Cost" — https://www.promptquorum.com/local-llms/local-llm-workstation-build (InsiderLLM tracker, 111 US eBay sold listings, 6–25 November 2026)
- [2] LocalAIMaster, "Best PC for Local LLMs: 3 Builds" — https://localaimaster.com/blog/ai-workstation-cooling-guide (retail prices checked 2026-11-02)
- [3] CloudPick, "H100 Rental Price in December 2026" — https://cloudpick.dev/h100-rental-price (rates read from provider pricing pages, 2026-12-06)
- [4] Cloud GPU Rental Price Index, first edition — https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7 (captured 2026-12-02)
- [5] PocketRL — https://arxiv.org/abs/2611.37942 (Show HN: https://github.com/dualverse-ai/pocketrl, 2026-11-30)
