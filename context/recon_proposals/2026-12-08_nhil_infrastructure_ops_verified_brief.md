# Verified Brief: nhil_infrastructure_ops — 2026-12-08

**Angle Type:** Synthesis · **Persona:** it_ops_leader · **Surface:** aichieve.net
**Decision the reader is facing:** Whether to treat queues of demand — power requests, connections, automated change traffic — as capacity or as unpriced risk requiring admission control.
**Thesis:** Un-audited bulk is December 2026's shared failure mode: ERCOT is purging >300 GW of paper load from the Texas queue while keeping 66.4 GW, and Microsoft's own RCA shows Exchange Online failing worldwide when routine maintenance traffic filled a connection queue faster than servers could drain it.

| # | Source | URL | Retrieved | Figure | Measured | Class |
|---|---|---|---|---|---|---|
| 1 | Oncor Q3 2026 results (via DatacenterFeed) | https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026 | 2026-12-08 | 795 large-load requests at 2026-09-30, ~293 GW from data centers | 795 / ~293 GW | primary (utility-reported figures relayed by dated trade press) |
| 2 | same | same | 2026-12-08 | Record 33.3-GW peak; 293 GW ≈ 8.8× peak; Batch Zero submissions 45 GW ≈ +135% of peak | 33.3 GW / 8.8× / 45 GW / +135% | primary (same) |
| 3 | same | same | 2026-12-08 | ~$6.0B customer collateral ($2.0B Batch Zero); ERCOT classified ~24 GW base load (10 GW energized), 21 GW studied; audit expected Dec 2026 | $6.0B / $2.0B / 24 / 10 / 21 GW | primary (same) |
| 4 | Latitude Media, "Texas data centers are staring down a December limbo" | https://www.latitudemedia.com/news/texas-data-centers-are-staring-down-a-december-limbo/ | 2026-12-08 | ERCOT provisionally kept ~200 projects totaling 66.4 GW; shut out 350+ projects totaling >300 GW; ~170 GW still waiting | 200 / 66.4 GW / 350+ / >300 GW / ~170 GW | primary (Latitude Intelligence analysis) |
| 5 | same | same | 2026-12-08 | Dec. 10: ERCOT files verification and community-impact reports deciding which facilities "passed" the audit | Dec. 10, 2026 | primary (same) |
| 6 | Microsoft Exchange Online RCA quoted on NANOG | https://seclists.org/nanog/2026/Nov/92 | 2026-12-08 | Preliminary root (EX1550543/MO1550821): "traffic shifts during standard network maintenance and upgrades exposed a latent bug causing a rapidly increasing number of requests to queue for processing… the affected servers exhausted their available processing capacity and could no longer accept new connections, resulting in widespread service access failures." | verbatim quote, dated 2026-11-16 thread (quoting Microsoft's own RCA) | primary (first-party RCA, archived in NANOG thread) |

## Verification rulings

- Claim A1 [VERIFIED] — 795-request queue and ~293 GW data-center share matched verbatim in the fetched DatacenterFeed article's own description and body.
- Claim A2 [VERIFIED] — 33.3-GW record peak, the 293/33.3 ≈ 8.8 ratio, 45 GW Batch Zero ≈ +135% of peak all matched in the fetched page.
- Claim A3 [VERIFIED] — $6.0B collateral ($2.0B Batch Zero-tied), ~24 GW base load with 10 GW energized, 21 GW studied, ERCOT audit expected December 2026 all matched in the fetched page.
- Claim A4 [VERIFIED] — Latitude Media page fetched directly: "provisionally let some 200 projects totaling 66.4 gigawatts keep their place in line, and has already shut out over 350 projects totaling more than 300 GW… nearly 170 GW worth of projects still waiting" matched verbatim; Latitude Intelligence is named as the source of the queue analysis.
- Claim A5 [VERIFIED] — the same fetched Latitude page states "On Dec. 10, ERCOT will file its verification and community impact reports for the data centers in the queue, which will determine which facilities 'passed' the audit."
- Claim B1 [VERIFIED] — the NANOG thread (dated Tue, 17 Nov 2026 UTC, quoting a 2026-11-16 17:34 post) quotes Microsoft's preliminary RCA verbatim, including the latent-bug trigger ("traffic shifts during standard network maintenance") and the exhaustion mechanism ("exhausted their available processing capacity and could no longer accept new connections, resulting in widespread service access failures"); incident references EX1550543 and MO1550821 both present.

- **Leg A (ERCOT/Oncor queue purge):** Every figure matched at the fetched sources. Caveat carried into the article: interconnection requests are not commitments — the DatacenterFeed page itself says "Queue requests are not load that will necessarily be built," and the article must not present 293 GW as demand that will materialize.
- **Leg B (Exchange Online RCA):** Microsoft's RCA is preliminary ("While our analysis of the underlying root cause is ongoing") — the article must label it as such and attribute the quote to Microsoft's incident communications as relayed in the NANOG thread, not to the thread's posters.
- **Bridge:** Both legs dated in-window (2026-11-05, 2026-11-16); neither source references the other; the queue/admission-control collision is the article's own synthesis.
- **Excluded figures:** Vera Rubin/A5X GA and 80k/960k-GPU scaling targets (row #1 of the signals file) appear only as runner-up context; they are stated plans, not installed capacity, and carry no price — not load-bearing here.
