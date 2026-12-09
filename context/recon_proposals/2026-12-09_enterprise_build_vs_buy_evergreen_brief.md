# Evergreen Brief: enterprise_build_vs_buy — 2026-12-09
**Archetype:** evergreen
**Vertical:** enterprise_build_vs_buy
**Persona:** eng_leader
**Decision the reader is facing:** When a production service sits directly on one third-party API, do we spend engineering days building the local cache, queue and secondary-provider fallback now — or keep paying the upstream bill and eat the outage exposure?
**Durability:** The pricing of the single-dependency exposure is arithmetic on published vendor rates and measured labour medians, not a news cycle. The Google Geocoding SKUs are pay-as-you-go at $0.005–$0.004 per request as of the page's 2026-11-19 update; the SRE retry-budget guidance (60 retries per minute per process) is a decade-stable engineering rule reprinted unchanged in the SRE book; the O*NET wage vintage is 2025, refreshed annually. All figures dated; the decision rule stays true in 12 months.
**De-dup:** `2026-12-02_enterprise_build_vs_buy_evergreen_brief` is this vertical's nearest prior artifact — it argues the maintenance-hours tax of build-instead-of-buy (Atlassian/DX 8-hour weeks, Stripe 17.3/41.1 hours). This brief prices a different lever: the failure surface of buy-side dependencies (upstream outage → SLA penalty) and the cost of the fallback fabric, not the maintenance cost of home-built tooling. Cross-vertical grep checked: `published/2026-10-10_self-hosting-break-even-one-hour-a-year.md` and `published/2026-10-06_cloud-repatriation-break-even.md` are infrastructure TCO, not upstream-dependency failure pricing; `published/2026-11-11_your-rate-limit-1-39-a-second.md` (this vertical) priced quota ladders, not outages. Checked-and-dropped.
**Thesis:** A single uncached third-party API dependency is an uninsured outage option you hold on the vendor's behalf: the fallback fabric (retry budget, local geospatial cache, secondary provider) has a computable price in engineer-days, and at published per-request rates the vendor bill you are "saving" is rounding error against one bad upstream afternoon.
**Lead:** From §2's evidence sources — the vertical's own `primary_angles` entry "api ingestion and third-party service redundancy costs and fallback layers", plus `context/growth_os/customer-truth.md` anecdote 3 (a B2B logistics SaaS took $85,000 in SLA penalties from one 9-hour geocoding-provider degradation; the queue + Redis cache + secondary provider that ended it cost $6,500).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Google Maps Platform docs — Geocoding usage & billing (page updated 2026-11-19) | https://developers.google.com/maps/documentation/geocoding/usage-and-billing | 2026-12-09 | $0.005 to $0.004 per request for the Geocoding SKU — one million geocodes bill at roughly $4,000–$5,000, the "expensive dependency" that a cache layer exists to amortise (page also states a 3,000 queries-per-minute limit, carried in prose) | vendor claim |
| 2 | Google SRE Book — Addressing Cascading Failures | https://sre.google/sre-book/addressing-cascading-failures/ | 2026-12-09 | 60 retries per minute as the per-process retry budget, beyond which the client fails requests instead of retrying — the canonical first-party rule that an unbounded retry fabric amplifies the upstream outage it was meant to survive | measured |
| 3 | O*NET OnLine — Software Developers 15-1252.00 (2025 wage vintage) | https://onetonline.org/link/summary/15-1252.00 | 2026-12-09 | $65.38 hourly, $135,980 annual median wages (2025) — the measured labour rate that prices building the cache/queue/fallback layer in engineer-days against the vendor's per-request bill | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Pricing the fallback: what a single third-party API dependency really costs | 9 | 8 | 8 | 9 | 8.5 | **winner** |
| Egress-line pricing of observability data | 6 | 5 | 8 | 6 | 6.2 | dropped — news-adjacent (Cloudflare pricing switch 2026-12-01 already covered by today's news track) |
| Secrets-manager billing object (AWS secret vs Google version) | 8 | 8 | 9 | 7 | 8.0 | dropped — already published 2026-11-18 in this vertical |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:27fe09fc69" dedup="matched a prior artifact: 2026-12-02_enterprise_build_vs_buy" window_days=180 checked_at=2026-12-09T19:01:49+00:00 -->
<!-- evergreen-gate:end -->
