# Signals: nhil_infrastructure_ops — 2026-12-08
**Window:** 2026-11-08 → 2026-12-08
**Queries run:** 9 (web_search × 7 date-agnostic fallbacks, HN Algolia by-date × 1, host_probe × 2)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Google Cloud A5X (Vera Rubin NVL72) hit general availability | https://shattered.io/google-cloud-a5x-vera-rubin-960000-gpus-november-ga-2026 | 2026-11-06 | GA on 2026-11-06 (announced 2026-10-21 at GTC Berlin); A5X runs on Vera Rubin NVL72 with Google's 4th-gen advanced liquid cooling; design ceiling stated as up to 80,000 Rubin GPUs per site and 960,000 across sites — scaling targets, not installed capacity; no price published. | rack power density 40kW-100kW and thermal limits | 78 |
| 2 | Oncor Q3 2026: data-center transmission queue reaches 293 GW | https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026 | 2026-11-05 | 795 large-load requests in Oncor's transmission queue at 2026-09-30, including ~293 GW from data centers and ~19 GW other industrial; ~45 GW Batch Zero at Oncor ≈ +135% of its ~33 GW system peak; ~$6.0B customer collateral; ERCOT audit of qualifications expected Dec 2026. | substation interconnection queues and behind-the-meter power | 88 |
| 3 | ERCOT Batch Zero purge: most data-center requests shut out of the queue | https://citiesservedbyoncor.org/news-roundup-november-2026 (citing Latitude Media, 2026-11-16) | 2026-11-16 | ERCOT provisionally kept ~200 projects totaling 66.4 GW in line and shut out 350+ projects totaling >300 GW; ~170 GW still awaiting a Texas green light per Latitude Intelligence; ERCOT targets a final data-center community-impact report on 2026-12-10. Requests are option pools, not commitments. | substation interconnection queues and behind-the-meter power | 85 |
| 4 | Microsoft Exchange Online global access failures — routine maintenance as root cause | https://seclists.org/nanog/2026/Nov/92 | 2026-11-16 | Microsoft preliminary RCA (EX1550543 / MO1550821, quoted in NANOG thread): traffic shifts during standard network maintenance and upgrades exposed a latent bug; request queue grew rapidly until affected servers exhausted processing capacity and could not accept new connections — widespread service access failures. Change velocity, not a component, was the failure mechanism. | closed-loop self-healing telemetry boundaries | 84 |

**Dating note:** all four rows carry an in-window event/publication date observed on the cited page or its dated announcement; none are observation-dated standing records.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=4 candidates=0 heuristic=- window=2026-11-08..2026-12-08 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

## Dated background
- NVIDIA Vera Rubin "ramping into full production" — 2026-08-26 (8-K), outside window.
- LBNL Queued Up: ~2,060 GW national interconnection queue, data through end-2025 — outside window, background for the queue story.
