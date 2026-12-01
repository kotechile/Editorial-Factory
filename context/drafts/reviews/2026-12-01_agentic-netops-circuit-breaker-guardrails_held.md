---
title: "Give the Agent a Circuit Breaker"
vertical: nhil_infrastructure_ops
persona: it_ops_leader
kind: evergreen
archetype: evergreen
evergreen: true
one_big_thing: "An autonomous NetOps agent that reroutes traffic without a change budget, an external rate limiter and a reachable kill switch is a flapping-route generator — and the guardrails it needs were standardized in 1998."
date: 2026-12-01
slug: agentic-netops-circuit-breaker-guardrails
synthesis: false
sources:
  - https://www.rfc-editor.org/rfc/rfc2439.html
  - https://www.rfc-editor.org/info/rfc7196
  - https://www.ripe.net/publications/docs/ripe-580
  - https://outagecost.com/cost-of-data-center-downtime
---

<!-- lead -->
An agentic NetOps remediator saw packet loss on an upstream link and did what it was built to do: reroute. It rewrote Border Gateway Protocol (BGP) communities — the tags routers use to steer traffic between networks [1]. The change set off a flap. The flap changed the agent's own inputs, so it changed the routes again. In 4 minutes the system cycled 18 times. An engineer ended it by pulling the console cable.

The stakes are not hypothetical. Uptime Institute's 2026 Annual Outage Analysis says 1 in 5 major outages now costs more than $1 million, and 57% of operators' last major outage cost more than $100,000 [4]. An agent that turns one fault into a storm does not add a new failure class. It multiplies how often the one you already have occurs — on the night your change window is closed.

## At a glance

<!-- tldr -->
This article is for IT and NetOps leaders deciding whether to let an autonomous remediator touch the routing plane. The finding: an agent without a change budget, an external rate limiter and a reachable kill switch becomes a flapping-route generator, and the fix was standardized in 1998.

## The big picture:

<!-- tension -->
The failure is old; the agent is new. BGP route flap damping — a rule that punishes routes for changing too often — was first specified in 1998, in the Request for Comments (RFC) standard RFC 2439 [1]. Its purpose was to stop routers on Internet Protocol (IP) networks from doing exactly what the remediator did: reacting too fast to instability until one bad link drags the whole routing table down.

The 1998 standard works like a demerit system [1]. A route that withdraws gains a score. Past the suppress limit, the router ignores the route. Past the reuse limit, it comes back. The worked example tracks a route cycling on a 4-minute period — the same rhythm as the 18-loop brownout above — and shows the route stays suppressed for a bounded 9-11 minutes after the line steadies, under a 15-minute cap [1]. The scores decay on a timer, so trust returns by arithmetic, not by anyone's judgment.

Then the field data forced revisions. In 2012, RIPE (the European routing operators group) measured the damage directly: the old suppress limit of 2,000 cut BGP churn by 47% but silenced 14% of all prefixes at some point [3]. In 2014, RFC 7196 raised the numbers after those field measurements showed the old defaults silenced healthy routes [2]. When I first read that timeline, I had to go through it twice before it landed: every guardrail an agentic NetOps deployment needs already exists in the routing standards, written before any of this software could ask for write access.

The people who wrote them grasped a point most agent frameworks still miss. The rate limit must live outside the loop that misbehaves. The damping function does not advise the router. It acts on the router's output, no matter what the router wants.

## By the numbers

- **$1 million+:** the cost of 1 in 5 major outages, while 57% of operators' last major outage topped $100,000 (Uptime Institute, 2026) [4].
- **47% vs 14%:** the old suppress limit of 2,000 cut BGP churn by 47% while silencing 14% of all prefixes [3].
- **19%:** update-rate reduction at a suppress limit of 6,000, with 90% fewer routes flagged than at the old default [2].
- **9-11 minutes:** how long a 4-minute-period oscillating route stays suppressed after the line steadies, under a 15-minute cap [1].

## What I'd watch:

<!-- tactical-insight -->
Three mechanisms are what operators install before giving an agent write access to the routing plane.

**1. A change budget, enforced outside the agent.** The agent can only ask: move traffic from transit A to transit B. A separate shim decides if the ask runs. It keeps hard counters — at most N changes per hour per device, a cooldown between two changes to the same route, and a hard stop after M changes in any rolling window. When the budget is gone, the shim returns an error and pages a human. The agent cannot loop, because the loop is broken by code it cannot reach. Field notes from adjacent agentic deployments tell the same story: without a step budget, one team watched an unconstrained loop run for 45 minutes before rate limits stopped it; the fix was a hard step limit plus a cost cap.

**2. Damping with modern limits, applied to agent-written changes.** The teams who re-enabled damping use a suppress limit of at least 6,000 — that trims the update rate by about 19% while flagging 90% fewer routes [2] — and 12,000 if they run conservative estates [2]. As an agent rule: a change to a route that was just unstable should cost more than a change to a steady one, and trust should recover on a decay timer, not on a human's memory. What I am watching on any such deployment is the decay timer, because that is the number no dashboard shows.

**3. A kill path that never routes through the agent.** When the remediator is the thing misbehaving, asking it to stop is not a control. The teams who deploy these agents keep the break out-of-band: a console or management-plane cut that revokes the agent's write access without touching the data plane, plus a one-command revert to the last known-good config. In the 4-minute brownout, the fix worked because someone was standing next to the box.

## The catch

<!-- nuanced-takeaway -->
Damping done badly is its own outage. My read on the trade-off is blunt: over-tune rather than under-tune. That 14%-of-prefixes number is the warning [3] — a low suppress limit silences healthy routes, and a small flap then causes reachability loss that outlives the fault. Set the limit at 6,000 or higher, keep the hold cap short, and drill the full chain — budget, damping, revert — in a lab with a route generator, not in production on the night of a real fault.

Change budgets, damping timers and out-of-band kill paths are decades-old plumbing. An autonomous agent is exactly the kind of machine that plumbing was built for, now writing configs instead of withdrawing routes. The question for IT leaders is not whether the model is smart enough to run NetOps. It is whether the ceiling above the model exists — and who can reach it at 2 a.m., when the ceiling is the only thing that works.

## Sources
- [1] RFC 2439, BGP Route Flap Damping — https://www.rfc-editor.org/rfc/rfc2439.html
- [2] RFC 7196, Making Route Flap Damping Usable — https://www.rfc-editor.org/info/rfc7196
- [3] RIPE-580, Routing WG Recommendations on Route Flap Damping — https://www.ripe.net/publications/docs/ripe-580
- [4] Uptime Institute Annual Outage Analysis 2026 — https://outagecost.com/cost-of-data-center-downtime
