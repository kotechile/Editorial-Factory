# Verified Brief: workstation_compute_economics — 2026-12-08

**Angle Type:** Synthesis · **Persona:** infra_engineer · **Surface:** aichieve.net
**Decision the reader is facing:** Buy an RTX 5090-class workstation or rent cloud GPU hours, priced at what each side actually costs in December 2026.
**Thesis:** At the real street price the buy-vs-rent crossover has moved: a used RTX 5090 changed hands at a median $6,000 (111 US eBay sold listings, 6–25 Nov 2026) — three times MSRP — which at the cheapest H100 median on the December rental table ($2.40/hr) is ~2,500 GPU-hours of cloud, with the identical-silicon 1.8× provider spread swinging the crossover between ~744 and ~2,500 hours.

| # | Source | URL | Retrieved | Figure | Measured | Class |
|---|--------|-----|-----------|--------|----------|-------|
| 1 | InsiderLLM price tracker as reported by PromptQuorum | https://www.promptquorum.com/local-llms/local-llm-workstation-build | 2026-12-08 | Used RTX 5090 $5,660–6,200, median $6,000, 111 US eBay sold listings 2026-11-06→11-25, vs $1,999 MSRP | $5,660–6,200 / $6,000 / 111 listings / $1,999 | tracker (sold-listing data relayed with methodology and window) |
| 2 | LocalAIMaster build guide | https://localaimaster.com/blog/ai-workstation-cooling-guide | 2026-12-08 | RTX 5090 MSRP $1,999 Founders Edition out of stock; cheapest buyable partner card $3,340 (Walmart, 2026-11-02, down from $4,649.95); GIGABYTE AORUS $6,599 on NVIDIA marketplace; sellers $9,499+ | $1,999 / $3,340 / $6,599 / $9,499+ | first-party build log with dated retail checks (2026-11-02) |
| 3 | CloudPick H100 rental table | https://cloudpick.dev/h100-rental-price | 2026-12-08 | H100 80GB on-demand read from nine providers' pricing pages 2026-12-06: Vast.ai SXM median $2.40/hr, RunPod SXM $4.39, Jarvis $3.49, Modal $4.29, Crusoe $6.30, CoreWeave $8.07 (8-GPU node rate) | $2.40 / $4.39 / $6.30 / $8.07 | aggregator with per-provider source links, dated read (2026-12-06) |
| 4 | Cloud GPU Rental Price Index, first edition | https://dev.to/wayne_lay_957709c8ebac47a/cloud-gpu-rental-price-index-december-2026-4bj7 | 2026-12-08 | Basket median $6.79 per 1M output tokens ($2.33/GPU-hr), captured 2026-12-02; identical H100 80GB SXM at $2.47/$4.39/$4.41 (1.8× spread); A5000 $0.27/hr = 3.7× cheaper per token than H100 | $6.79 / $2.33 / 1.8× / 3.7× | dated methodology-published index |
| 5 | PocketRL (arXiv) | https://arxiv.org/abs/2611.37942 | 2026-12-08 | RL training of a 7B LLM on one RTX 5090; HN Show HN (2026-11-30) headline states $4.71 total | $4.71 (Show HN headline) | primary paper; cost figure carried from Show HN — treat as author-reported |

## Verification rulings

- Claim 1 [VERIFIED] — fetched page line 182 states verbatim: "used RTX 5090 cards at $5,660–6,200 (median $6,000; 111 US eBay sold listings, 6–25 November 2026) against a $1,999 MSRP"; parts table row "1× RTX 5090 (used) | 32 GB | $5,660–6,200".
- Claim 2 [VERIFIED against 2026-11-02 retail snapshot] — LocalAIMaster's page states the $1,999 MSRP/stock status, the $3,340 Walmart price dated 2026-11-02 and marketplace listings; carried as a dated snapshot, not a live quote.
- Claim 3 [VERIFIED] — CloudPick page (dated 2026-12-06) states "$2.34 to $4.59 an hour across the nine providers", Vast.ai H100 SXM median $2.40, RunPod SXM $4.39, Crusoe $6.30, CoreWeave $8.07 "for a rate that assumes an eight-GPU node" — CoreWeave's figure must be labeled as a node rate, not a single-GPU rate.
- Claim 4 [VERIFIED] — dev.to index page states $6.79/1M output tokens, $2.33/GPU-hr basket median, "identical H100 80 GB SXM silicon … at $2.47, $4.39 and $4.41 … a 1.8× spread", A5000 3.7×-cheaper-per-token line. First edition = baseline, no before/after price move claimed.
- Claim 5 [PARTIAL] — arXiv abstract verified via API that PocketRL trains a 7B LLM with RL on one RTX 5090; the $4.71 figure is the Show HN title's number and is NOT on the abstract. Use only as "its authors report a $4.71 run" with the HN link, or drop.

- **Leg A (hardware inflation):** Both sources agree the MSRP card does not exist at MSRP; the tracker gives a range with a listing window. Caveat for the article: prices are US-market sold listings; direction is uncertain — the PromptQuorum page itself says "Nobody can promise the direction."
- **Leg B (rental economics):** Both sources are dated December 2026 reads of published rates; neither is a quote. Caveats carried into the article: CoreWeave's $8.07 assumes an 8-GPU node; Vast.ai's median is a live marketplace median, not a fixed list price; hourly rate does not predict token price.
- **Bridge:** Legs dated 2026-11-25 and 2026-12-06, both in-window; neither references the other; the ~2,500-hours crossover (6000/2.40 = 2500 h; 6000/8.07 ≈ 744 h) is arithmetic on the two sources' own figures and must be presented as such, not as either publisher's finding.
- **Excluded figures:** thundercompute hyperscaler-premium table (page dated 2026-11-04, outside window) — dropped entirely. RTX PRO 6000 $16,000 and DDR5 +500% (Aug 2026) — background only, no argument may rest on them.
