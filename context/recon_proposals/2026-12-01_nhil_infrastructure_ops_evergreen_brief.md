# Evergreen Brief: nhil_infrastructure_ops — 2026-12-01
**Archetype:** evergreen
**Vertical:** nhil_infrastructure_ops
**Persona:** it_ops_leader
**Decision the reader is facing:** Whether to let an agentic NetOps remediator touch the routing/config plane, and if so which deterministic guardrails (change budgets, external rate limiters, flap damping, out-of-band kill path) to install before the first 2 AM oscillation — the moment it bites is the first upstream packet-loss event the agent is asked to "fix".
**Durability:** The routing-plane physics are standards, not news: RFC 2439 (1998) documents why a flapping route damps and unstabilizes on clockwork, RFC 7196 (2014) fixes the damping thresholds, RIPE-580 fixes the churn numbers, and the Uptime Institute outage-cost trend is a standing annual finding — all of this stays true in 12 months. Figures are as of the 2026 Annual Outage Analysis (published May 2026), accessed 2026-12-01; the RFC/RIPE figures are standards and 2010–2014 measurement studies with no expiry.
**De-dup:** The nearest prior artifact for this vertical in the last 180 days is the 2026-11-10 evergreen brief on certificate lifetimes in air-gapped ensembles (published as "Your Substation Waits 55 Months" was power; the certificate piece is renewal rates) — different mechanism (PKI renewal cadence, not routing-plane rate limiting); also checked-and-dropped: the 2026-10-13 brief (substation/interconnection) and the 2026-10-13 verified brief. No published article in the corpus argues the BGP-agent-circuit-breaker mechanism (grep of published/ + context/recon_proposals/ for bgp/route flap matches only this vertical's own briefs).
**Thesis:** An autonomous NetOps agent that changes routes without a deterministic change budget, an out-of-context rate limiter and a hardware-reachable kill path is a flapping route generator — and the guardrails it needs were already standardized in 1998, so the deployment decision is configuration, not invention.

**Lead:** The vertical's own beat *deterministic guardrails for agentic NetOps* (`primary_angles[0]`, the one angle with no published artifact yet), the persona's want of "closed-loop NHIL guardrails" (`context/personas.json` → `it_ops_leader`), and `context/growth_os/customer-truth.md` anecdote 1 (an agentic NetOps remediator that oscillated 18 times in 4 minutes on BGP communities until an engineer pulled the console cable). The specific material is the route-flap damping math in RFC 2439/7196 and RIPE-580, which reads today as a guardrail spec for machine-written config changes.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | RFC 2439, BGP Route Flap Damping (rfc-editor.org) | https://www.rfc-editor.org/rfc/rfc2439.html | 2026-12-01 | 9-11 minutes: routes oscillating over a 4-minute period stop being suppressed within 9-11 minutes after becoming stable; the standard defines suppress/reuse thresholds, a decay half-life and a 15-minute maximum hold-down cap. | measured |
| 2 | RFC 7196, Making Route Flap Damping Usable (rfc-editor.org) | https://www.rfc-editor.org/info/rfc7196 | 2026-12-01 | 19%: with a suppress threshold of 6,000 the BGP update rate is reduced by 19% versus no damping; 90% fewer prefixes are damped than at the 2,000 default; conservative operators configure no less than 12,000. | measured |
| 3 | RIPE-580, Routing WG Recommendations on Route Flap Damping (HTML) | https://www.ripe.net/publications/docs/ripe-580 | 2026-12-01 | 47%: the default suppress value of 2,000 reduced BGP churn by 47% but suppressed 14% of prefixes; RIPE Routing-WG recommends operators configure at least 6,000 and vendors raise the maximum to 50,000. | measured |
| 4 | Uptime Institute Annual Outage Analysis 2026 (via outagecost.com benchmarks page) | https://outagecost.com/cost-of-data-center-downtime | 2026-12-01 | 57%: of operators, said their most recent major outage cost more than $100,000, and 1 in 5 said more than $1 million (second year running). | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Deterministic guardrails for agentic NetOps (circuit breakers, change budgets, flap damping) | 9 | 9 | 9 | 9 | 9.0 | proceed — drafted below |
| Rack power density 40-100kW thermal ceilings | 7 | 7 | 6 | 6 | 6.5 | deferred — overlaps published power pieces |
| Sovereign SLM inference vs confidential cloud | 7 | 8 | 6 | 6 | 6.7 | deferred — 2026-11-10 brief covered the air-gapped estate |

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=3 decision="sha1:2cf855cda6" dedup="matched a prior artifact: 2026-11-10" window_days=180 checked_at=2026-12-01T18:02:30+00:00 -->
<!-- evergreen-gate:end -->
