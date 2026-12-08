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
image_alt: ""
---

<!-- lead -->
Your GPU power cost tops out at pocket change — about $675 a year if the card never sleeps — so the electricity line people quote to kill local inference is too small to decide anything [4]. For an infra engineer sizing a box, that moves the real decision off watts and onto duty cycle and the price tag. The record backs this up. The RTX (Nvidia's GeForce card line) 5090 Founders Edition — a graphics processing unit (GPU), the card that runs the model — carries a 575W total graphics power (TGP) cap, yet Tom's Hardware measured it in real games and still calls the cap a limit it rarely reaches [1]. Even at the cap, power is a rounding error next to what the same silicon rents for [4].

<!-- tldr -->
## At a glance
Local inference bills pennies at the wall. A flagship card at its power cap costs about 8 cents an hour; a small serving rig costs about 2 cents asleep. Rental rates run six to thirty times higher, so duty cycle and the price tag decide — not the plug.

<!-- tension -->
## Why watts were never the decision
The facts here are unusually stable. Nvidia set the 575W cap when the Blackwell generation launched in 2025, and reviewers have measured real draw below it since day one [1]. Then, in August 2026, a benchmark team power-tested 18 open models on a 4060 Ti 16GB [2]. Its idle and load bands are the numbers engineers still quote. Only the rental row is dated: the marketplace median in the December snapshot was captured on December 2 [5].

How the bill is built. Take watts, hours, and your retail rate, and multiply. A 575W card at the 13.41¢ commercial rate bills 7.7¢ per GPU-hour — about $675 a year if it never sleeps [4]. A small serving rig is cheaper by an order of magnitude. The benchmark's own bands put the 4060 Ti at 12–26W asleep and 63–130W under load [2]. The rental market tells the other half. A 4090-class card rents for 47¢ an hour [5]. Even the flagship's full draw bills about a sixth of that.

## By the numbers
- **7.7¢ per GPU-hour:** what a 575W flagship bills at its cap, about $675 a year at 24/7 [4].
- **12–26W idle:** the small serving card's asleep draw, costing $14–31 across an always-on year [2].
- **47¢ per hour:** the marketplace median to rent a 4090-class GPU, from the December 2026 snapshot [5].

<!-- tactical-insight -->
## What I'd watch
The people closest to this story are not agonizing over watts; they are counting serving hours. What I find hard to square with the argument that electricity kills local inference is the small rig's idle year: it costs less than nine round-the-clock days of renting the same class at the market rate [2]. That inversion is where the decision actually lives. So track three things. Your own duty cycle comes first, because a box that serves part of the day bills a fraction of the always-on figure. The rental row comes next, because the snapshot drifts [5]. Your rate class comes last, because homes pay the household average, about a quarter above the commercial figure used here [4]. The same reasoning runs through [Planning tools buy capability, not autonomy](/planning-ai-buys-capability-not-autonomy/): the sticker is rarely where the decision lives.

<!-- nuanced-takeaway -->
## The catch
The honest limit is that cheap power does not make the box free — it makes watts the wrong place to spend attention. The price tag and the duty cycle are where the money is. The rental row is the one input that expires, because it is a market snapshot, not a spec [5]. The power cap is a ceiling, not a typical draw: the card sits below it most of the time [1]. A home reader pays a premium on top. The household average that the Energy Information Administration (EIA) publishes sits about a quarter above the commercial figure used here, so every number scales up [4]. The box that earns its keep around the clock is the small one. The flagship's case rests on capability, not on the plug.

## Sources
- [1] Tom's Hardware, "Nvidia GeForce RTX 5090 Founders Edition review" (Power, Clocks, Temps and Noise, p.8) — https://www.tomshardware.com/pc-components/gpus/nvidia-geforce-rtx-5090-review/8
- [2] arXiv 2608.00008, "Energy Efficiency of Locally Deployed LLMs: A Preliminary Quantitative GPU Power Benchmark on Consumer Hardware" — https://arxiv.org/html/2608.00008
- [3] arXiv 2604.09048, "Watt Counts: Energy-Aware Benchmark for Sustainable LLM Inference on Heterogeneous GPU Architectures" — https://arxiv.org/html/2604.09048v1
- [4] U.S. EIA, "Electricity explained: prices and factors affecting prices" — https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php
- [5] Cloud GPU Rental Price Index (CloudPick, via DEV), "December 2026, first edition" — https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7
