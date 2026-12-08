---
title: "Your GPU Power Cost: 7.7 Cents an Hour"
vertical: workstation_compute_economics
meta_title: "Your GPU Power Cost: 7.7 Cents an Hour"
meta_description: "A 575W flagship GPU running around the clock bills about 7.7 cents per GPU-hour in electricity — roughly $675 a year — so duty cycle, not watts, decides whether local inference pays."
primary_keyword: "GPU power cost"
secondary_keywords: ["local inference electricity cost", "GPU-hour power bill"]
kind: evergreen
archetype: evergreen
evergreen: true
persona: infra_engineer
one_big_thing: "Electricity never decides the local-inference question: a 575W flagship bills 7.7 cents per GPU-hour at its cap, so the real variables are duty cycle and purchase price, not watts."
date: 2026-12-08
slug: your-5090-power-bill-7-cents-an-hour
image_hero: ""
image_social: ""
image_alt: "Your GPU Power Costs 7.7 Cents An Hour. A flagship graphics card glowing under load inside an open workstation, backed by compressed rows"
image_path: "context/assets/illustrations/your-5090-power-bill-7-cents-an-hour/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_caption: "Your GPU Power Costs 7.7 Cents An Hour: A 575W card bills about $675 a year — duty cycle, not watts, is the real decision."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
Your GPU power cost tops out at pocket change — about $675 a year if the card never sleeps — so the electricity line people quote to kill local inference is too small to decide anything [4]. That matters for an infra engineer sizing a local inference box, because it moves the real decision off watts and onto duty cycle and the price tag. The record backs this up. The RTX (Nvidia's GeForce card line) 5090 Founders Edition — a graphics processing unit (GPU), the card that runs the model — carries a 575W total graphics power (TGP) cap, the ceiling the card is allowed to draw, yet Tom's Hardware measured it in real games and still calls the cap a limit it rarely reaches [1]. Even at that ceiling, power is a rounding error next to what the same silicon rents for by the hour.

<!-- tldr -->
## At a glance
An infra engineer sizing a local inference box needs to know what the plug bills at idle, at load, and at full draw. The answer: pennies per GPU-hour at U.S. commercial rates, an order of magnitude under renting — so duty cycle and purchase price decide, not watts.

<!-- tension -->
## Why watts were never the decision

The facts here are unusually stable, and the timeline is short. Nvidia set the 575W cap when the Blackwell generation launched in 2025, and reviewers have measured real draw below it since day one [1]. Then, in August 2026, a benchmark team power-tested 18 open models on a 4060 Ti 16GB [2]. Its idle and load bands are the numbers engineers still quote. Only the rental row is dated: the marketplace median in the December snapshot was captured on December 2 [5].

How the bill is built: take watts, multiply by hours, and multiply by your retail rate. A 575W card at the 13.41¢ commercial rate bills 7.7¢ per GPU-hour, which comes to about $56 a month if it never sleeps [4]. The commercial rate is what U.S. businesses paid on average in 2025, according to the Energy Information Administration (EIA), the federal statistics office for power prices [4].

The small serving rig is cheaper by an order of magnitude, and the bands show it. The benchmark's own numbers put the 4060 Ti at 12–26W asleep and 63–130W under load [2]. Run the same arithmetic and the busy small card bills 0.8–1.7¢ an hour at the wall — call it 2¢ at the top of the band. I read those bands twice before accepting what they imply: the small rig's entire idle year, $14–31, costs less than nine round-the-clock days of renting its class at the market rate [2].

The rental market tells the other half of the story. A 4090-class card rents for 47¢ an hour [5]. Even the flagship's full 575W draw bills about a sixth of that — 7.7¢ against 47¢ — and the small rig's load draw bills a thirtieth [4]. Electricity is the cheap line on every row of this comparison, like paying for shelf space while the inventory is what breaks you.

## By the numbers
- **7.7¢ per GPU-hour:** what a 575W flagship bills at its cap, about $675 a year at 24/7 [4].
- **12–26W idle:** the small serving card's asleep draw, costing $14–31 across an always-on year [2].
- **47¢ per hour:** the marketplace median to rent a 4090-class GPU, from the December 2026 snapshot [5].

<!-- tactical-insight -->
## What I'd watch
The people closest to this story are not agonizing over watts; they are counting serving hours. What I find hard to square with the claim that electricity kills local inference is that same inversion: a small always-on rig costs less per year than nine days of renting its class [2]. The decision lives in how many hours the box actually serves, not in what it draws.

So track three things, in order. Your own duty cycle comes first, because a box that serves part of the day bills a fraction of the always-on figure — the flagship year assumes every hour is on the clock [4]. The rental row comes next, because that snapshot drifts with the market while the watt figures do not [5]. Your rate class comes last: homes pay the household average, which sits about a quarter above the commercial figure used here, so every number in this piece scales up for a home reader [4].

<!-- nuanced-takeaway -->
## The catch
The honest limit is that cheap power does not make the box free — it makes watts the wrong place to spend attention. The price tag and the duty cycle are where the money is. The rental row is the one input that expires, because it is a market snapshot rather than a spec [5]. The power cap is a ceiling, not a typical draw: the card sits below it most of the time, so the worst case is what I quoted, not the expectation [1]. A home reader pays a premium on top of every figure here, since the household average runs about a quarter above the commercial rate [4]. The box that earns its keep around the clock is the small one, whose idle year costs pocket change — and the flagship's case rests on capability, not on the plug. The same reasoning runs through [Planning tools buy capability, not autonomy](/planning-ai-buys-capability-not-autonomy/): the sticker is rarely where the decision lives.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Self-Hosted AI: When to Buy vs Rent GPUs" -> /self-hosted-ai-when-to-buy-vs-rent-gpus/ [same site (aichieve.net); same category; topical overlap: cost, electricity, hour, local] Link "Self-Hosted AI: When to Buy vs Rent GPUs" in the section where the article touches cost, electricity, hour. -->
<!-- internal-link hint: "19 Minutes: Your Spot Discount's Real Bill" -> /19-minutes-your-spots-real-bill/ [same site (aichieve.net); same category; topical overlap: card, hour] Link "19 Minutes: Your Spot Discount's Real Bill" in the section where the article touches card, hour. -->
<!-- internal-link hint: "2,000 Fine-Tunes Cost You 5.5% Throughput" -> /2000-fine-tunes-one-card-55-throughput/ [same site (aichieve.net); same category; topical overlap: card, cost] Link "2,000 Fine-Tunes Cost You 5.5% Throughput" in the section where the article touches card, cost. -->
## Related reading

- [Self-Hosted AI: When to Buy vs Rent GPUs](/self-hosted-ai-when-to-buy-vs-rent-gpus/) — more on Major Purchases & Assets
- [19 Minutes: Your Spot Discount's Real Bill](/19-minutes-your-spots-real-bill/) — more on Major Purchases & Assets
- [2,000 Fine-Tunes Cost You 5.5% Throughput](/2000-fine-tunes-one-card-55-throughput/) — more on Major Purchases & Assets
<!-- internal-links:end -->

## Sources
- [1] Tom's Hardware, "Nvidia GeForce RTX 5090 Founders Edition review" (Power, Clocks, Temps and Noise, p.8) — https://www.tomshardware.com/pc-components/gpus/nvidia-geforce-rtx-5090-review/8
- [2] arXiv 2608.00008, "Energy Efficiency of Locally Deployed LLMs: A Preliminary Quantitative GPU Power Benchmark on Consumer Hardware" — https://arxiv.org/html/2608.00008
- [3] arXiv 2604.09048, "Watt Counts: Energy-Aware Benchmark for Sustainable LLM Inference on Heterogeneous GPU Architectures" — https://arxiv.org/html/2604.09048v1
- [4] U.S. EIA, "Electricity explained: prices and factors affecting prices" — https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php
- [5] Cloud GPU Rental Price Index (CloudPick, via DEV), "December 2026, first edition" — https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7
