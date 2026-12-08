---
title: "Fold the Sprawl: When to Merge Microservices Back Into One"
vertical: enterprise_tech_leadership
persona: eng_leader
one_big_thing: "Prime Video cut the cost of one monitoring service by more than 90% by folding it into a single service, and Segment gave up on more than 140 services the same way."
kind: evergreen
archetype: evergreen
evergreen: true
date: 2026-12-08
slug: fold-the-sprawl-consolidation-decision
meta_title: "Fold the Sprawl: When to Merge Microservices Back Into One"
meta_title_source: "derived_from_title"
meta_description: "Prime Video cut one service's infrastructure cost by more than 90% with a monolith. Segment folded more than 140 services into one. Here is the rule they used."
meta_description_source: "derived_from_lead"
---

<!-- lead -->
Prime Video cut the cost of one monitoring service by more than 90% by folding it into a single service [3]. Segment gave up on more than 140 services the same way [1].

<!-- tension -->

## The big picture:

Sprawl grows because each split solves a real problem on the day it happens. The bill shows up later, in deploy queues, on-call maps, and the weeks a new hire needs before their first change.

Segment hit that wall at scale. Its event pipeline had grown past 140 services, and the team called the overhead of managing all of them a huge tax [1]. The fix was to pull the whole pipeline back into a single service.

Amazon's own engineers reached the same answer on a smaller estate. The Prime Video team had built a watcher for stream quality from serverless parts. Each second of video forced state to jump between distributed pieces, and the fees for those jumps outran the value of the work. One service on shared compute did the same job for less than a tenth of the cost, and it handled thousands of streams [3].

The proof goes back further. Stack Overflow ran its whole question site network on one multi-tenant app across 9 primary web servers, and at peak that single app held about 500,000 live browser connections open [4][5].

One rule runs through all three cases: headcount. When the team is smaller than the estate, the estate stops paying for itself. That matches the standing position on this desk — microservices solve organizational scaling problems, not engineering problems, and monoliths with clean module boundaries win until you have hundreds of engineers.

This fold also has a mirror. Splitting a monolith carries its own measured premium, and it pays only where the debt grows faster than that premium [see: Splitting a monolith has its own price](/monolith-split-price-the-premium/).

## By the numbers

- **More than 90% — Prime Video's cost cut:** The drop in the cost of running its stream watcher after the team moved it from distributed serverless parts into one monolithic service on shared compute [3].
- **More than 140 — Segment's service count:** The number of services the team chose to merge into a single service after calling the overhead of managing them a huge tax [1].
- **32 to 46 — Shared-library changes per year:** Segment shipped 32 shared-library improvements in the microservice year, then 46 one year after the fold. The shared code got easier to improve once every part lived in one repo [1].
- **9 — Stack Overflow's primary web servers:** The fleet behind one multi-tenant app serving the whole question site network, as of the 2016 architecture edition [4].
- **500,000 — Live connections at peak:** The concurrent browser connections that same single app held open during peak traffic [5].

<!-- tactical-insight -->

## What I'd watch:

The teams that fold well treat it as a budgeting choice, not an architecture debate. I've watched three levers decide the outcome more than the design diagrams did.

The first lever is team size against service count. A service needs an owner with time. When the count of services runs ahead of the count of engineers, each service gets a fraction of an owner, and the fraction shows up as slow fixes. One org in the field file ran dozens of services on a mid-sized team; onboarding took weeks, and the fold into a couple of modular monoliths brought deploys from days down to minutes.

The second lever is where the cost sits. Prime Video's waste was not the work itself. It was the price of moving state between distributed pieces every second of video [3]. The seams that charge rent are the seams worth closing first.

The third lever is what the fold costs. Segment merged 120 unique dependencies into one version per dependency, and it called that step messy [1]. Caches also run colder after a fold: the small service that kept its control-plane data hot in memory now shares one process pool with thousands of workers, so the cache spreads thin and misses more [1]. Budget re-test time for both effects.

One place monoliths still lose: fleets with truly separate scaling needs, or wild swings between units. Stack Overflow's single app works because the estate is stable and one team knows it deeply [4].

<!-- nuanced-takeaway -->

## The catch

I keep coming back to the shape of the work in each case, because the fold is not free money.

Prime Video's watcher was compute-heavy with tiny pieces of state moving between parts — the exact shape that pays for merging [3]. Segment chose slower, riskier deploys of one big service in exchange for killing coordination overhead, and it spent real effort on tests to earn that trade [1]. Stack Overflow's fleet figures date to 2016; the point is the design, not the current server count [4].

The failure mode of a fold is not cost. It is ownership. One app that six teams must change on the same day rebuilds the queue the split was meant to remove. The rule that survives all three cases is narrower than "monoliths win": count the engineers, count the services, and fold until each service has a whole owner again.

<!-- internal-links -->

<!-- tldr -->

## At a glance

- **The Big Shift:** Prime Video cut one service's cost by more than 90% by merging distributed serverless parts into a monolith [3]; Segment merged more than 140 services into a single service a few years earlier [1].
- **Why It Matters:** Sprawl is a headcount mismatch. When services outnumber the engineers, the cost of coordination outruns the benefit of isolation.
- **What I'd Watch:** The three levers: team size against service count, the seams that charge rent to move state, and the re-test budget for merged dependencies and colder caches.
- **The Catch:** A fold pays for stable, compute-heavy work with thin state; one shared app that many teams must change at once rebuilds the original bottleneck.

## Sources
[1] Segment, "Goodbye Microservices" (2018) — https://segment.com/blog/goodbye-microservices/
[2] Segment, "Goodbye Microservices" (2018, shared-library velocity) — https://segment.com/blog/goodbye-microservices/
[3] Prime Video Tech, "Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%" (May 2023, archived snapshot) — https://web.archive.org/web/2023/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90
[4] Nick Craver, "Stack Overflow: The Architecture – 2016 Edition" (February 2016) — https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/
[5] Nick Craver, same edition, peak connection load — https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/
