# Evergreen Brief: workstation_compute_economics — 2026-12-08
**Archetype:** evergreen
**Vertical:** workstation_compute_economics
**Persona:** infra_engineer
**Decision the reader is facing:** An infra engineer sizing a local inference box has to settle, before buying or wiring the box, whether it can afford to stay on 24/7 — what its wall power actually bills per GPU-hour at idle, at serving load, and at TGP, and at what operating point that electricity line starts to matter against renting the same class of GPU by the hour.
**Durability:** The watt figures are silicon specs and lab measurements that do not move: the 5090's 575W TGP as of the 2025 Blackwell launch, the measured 4060 Ti serving draw as of the benchmark's 2026-08 publication, and the EIA retail rates as of the 2025 U.S. annual average (commercial 13.41¢/kWh, residential 17.30¢). The rental-rate row is a dated market snapshot as of 2026-12-02 — a number that drifts, but the argument survives a drift because electricity stays an order of magnitude under the rate at every plausible watt. In 12 months the ratios still hold; only the market-rate row needs a re-read.
**De-dup:** `2026-12-08_used-5090-rent-crossover` is this vertical's nearest prior artifact (published today) — it prices the used-card purchase against the rental crossover and carries no watt, electricity or duty-cycle claim, so this piece does not re-argue it. Also checked and dropped by hand: `2026-10-13_build-wait-payback-threshold` reuses the EIA rate page and an NVIDIA GPU page as standard references but prices engineer minutes in a build queue; `published/2026-10-24_your-homelab-heat-pays-back-45-cents` (personal_microeconomics_tinkering_tax, cross-vertical) argues heat-reuse rebate, a different mechanism; `published/2026-10-21_your-68k-tokens-cost-every-step` (gpu_hardware, cross-vertical) prices energy per output token, not the per-GPU-hour operating point; `published/2026-10-20_your-rent-bill-multiplies-by-22-97` prices transcoding rate cards. Corpus grep for `electricity|duty cycle|per GPU-hour|watt` across `published/` and briefs returned no article arguing this mechanism.
**Thesis:** The electricity line everyone quotes to kill local inference never gets big enough to decide anything: at U.S. commercial rates a 575W flagship at its cap bills 7.7¢ per GPU-hour (about $675 a year running 24/7), a small serving rig draws 12–26W asleep and 63–130W busy (2¢ an hour at the wall, $14–31 a year idle), so the real decision variables are duty cycle and the purchase, not watts — and the box that earns its keep on 24/7 is the small one, whose entire idle year costs less than nine days of the 47¢/hour market rate to rent its class by the hour.

**Lead:** The vertical's `primary_angles` list "local workstation build vs cloud gpu compute matrix" and the persona's wants in `context/personas.json` (capacity and run-cost certainty before a purchase); the operating-cost leg was seeded by the recurring field friction in `context/growth_os/customer-truth.md` (readers stall at the sticker because they cannot price the plug). Four of the five anchors are hosts already probed fetchable on this beat (tomshardware.com, eia.gov, arxiv.org, dev.to).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Tom's Hardware, "Nvidia GeForce RTX 5090 Founders Edition review" (Power, Clocks, Temps and Noise, p.8) | https://www.tomshardware.com/pc-components/gpus/nvidia-geforce-rtx-5090-review/8 | 2026-12-08 | 575W is the RTX 5090 FE's TGP cap, and the card's measured 4K RT-ultra average was 572W (Cyberpunk 2077) — "doesn't often come anywhere near that limit" | measured |
| 2 | arXiv 2608.00008, "Energy Efficiency of Locally Deployed LLMs: A Preliminary Quantitative GPU Power Benchmark on Consumer Hardware" | https://arxiv.org/html/2608.00008 | 2026-12-08 | 4060 Ti 16GB is the single consumer GPU on which 18 open-source LLMs (0.5B–7B) were power-benchmarked; the page's own bands: idle 12–26W, mean load 63–130W | measured |
| 3 | arXiv 2604.09048, "Watt Counts: Energy-Aware Benchmark for Sustainable LLM Inference on Heterogeneous GPU Architectures" | https://arxiv.org/html/2604.09048v1 | 2026-12-08 | 450W is the RTX 4090's TDP in the benchmark's GPU inventory table (the mid-class card the rental market prices) | vendor claim (spec column of a measured benchmark's inventory) |
| 4 | U.S. EIA, "Electricity explained: prices and factors affecting prices" | https://www.eia.gov/energyexplained/electricity/prices-and-factors-affecting-prices.php | 2026-12-08 | 13.41¢ per kWh is the 2025 U.S. average commercial retail electricity price (residential 17.30¢, the 2025 annual averages) | measured |
| 5 | Cloud GPU Rental Price Index (CloudPick, via DEV), "December 2026, first edition" | https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7 | 2026-12-08 | $0.47 is the Vast.ai marketplace median for an RTX 4090 captured 2026-12-02, against a basket median of $2.33 per GPU-hour | measured (market snapshot, dated) |

Derived figures (recomputed from rows 1–5, all at the 13.41¢ commercial rate): 575W × 13.41¢ = 7.7¢/GPU-hour and $675/yr at 24/7; 572W measured = 7.7¢/hr; 450W = 6.0¢/hr and $529/yr; idle 12–26W = 0.2–0.3¢/hr and $14–31/yr; busy small card 63–130W = 0.8–1.7¢/hr and $74–153/yr at 24/7. Comparison leg: 7.7¢/hr electricity is 16% of the 47¢/hr market rate to rent a 4090-class hour, and 3% of the $2.33 basket median; the small rig's idle year ($14–31) buys 30–66 rental hours — i.e. fewer than nine 24/7 days.

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The per-GPU-hour electricity bill: idle, serving and TGP operating points vs the rental rate | 9 | 8 | 9 | 8 | 8.6 | **winner** |
| PSU and breaker sizing for a two-card workstation (circuit capacity as the stacking ceiling) | 8 | 9 | 5 | 7 | 7.4 | dropped — no fetchable primary carries the circuit-capacity figure (NEC text is PDF/copyright-walled); revisit only with an HTML code mirror |
| Local small-card fleet vs one flagship (adapter fleet revisit) | 7 | 9 | 6 | 7 | 7.4 | dropped — re-argues the 2026-10-27 adapter-fleet mechanism |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=5 fetched=5 sources=5 hosts=4 decision="sha1:23ca8ca135" dedup="matched a prior artifact: 2026-12-08_used-5090-rent-crossove" window_days=180 checked_at=2026-12-08T19:33:18+00:00 -->
<!-- evergreen-gate:end -->
