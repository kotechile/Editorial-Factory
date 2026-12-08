---
title: "Fold Your Microservices: Prime Video Cut Costs 90%"
vertical: enterprise_tech_leadership
persona: eng_leader
one_big_thing: "Prime Video cut the cost of one monitoring service by more than 90% by folding it into a single service, and Segment gave up on more than 140 services the same way."
kind: evergreen
archetype: evergreen
evergreen: true
date: 2026-12-08
slug: fold-the-sprawl-consolidation-decision
meta_title: "Fold Your Microservices: Prime Video Cut Costs 90%"
meta_title_source: "derived_from_title"
meta_description: "Prime Video cut the cost of one monitoring service by more than 90% by folding it into a single service. Segment gave up on more than 140 services the same…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/fold-the-sprawl-consolidation-decision/featured.jpg"
image_style: "paper_collage"
image_model: "nanobanana"
image_alt: "When Microservices Fold Back Into One. Dozens of small cut-paper server silhouettes scattered on one half of a table, folded into a single"
image_caption: "When Microservices Fold Back Into One: When the team is smaller than the estate, the estate stops paying for itself."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
Prime Video cut the cost of one monitoring service by more than 90% by folding it into a single service [3]. Segment gave up on more than 140 services the same way [1].

<!-- tldr -->

## At a glance

Three engineering teams — Segment, Prime Video and Stack Overflow — published first-party numbers on folding a sprawling service estate back into one deployable. The finding: when services outnumber the people who own them, merging them back is the cheaper, measured move.

<!-- tension -->

## The big picture:

Sprawl grows because each split solves a real problem on the day it ships. The bill arrives later, in deploy queues, on-call maps, and the weeks a new hire needs before their first change. Three teams have now published what they paid when they stopped paying that bill.

Segment went first, in 2018. Its event pipeline had grown past 140 services, and the team called the overhead of managing all of them a huge tax [1]. The fix was blunt: pull the entire pipeline back into a single service. The work was not just deletion. Segment merged 120 unique dependencies into one version per dependency, and it called that step messy [1]. But the shared code got easier to improve once everything lived together — the team shipped 32 improvements to its shared libraries in the last microservice year, then 46 the year after the fold [2].

Stack Overflow is the older proof that one app can hold at real scale. Its 2016 architecture edition describes one multi-tenant application serving the whole question-site network, fed by 9 primary web servers [4]. At peak, that single app held about 500,000 live browser connections open [5]. No fleet of small services required.

Amazon's own engineers reached the same answer in May 2023, on a smaller estate. The Prime Video team had built a stream-quality watcher from serverless parts — Amazon Step Functions and Lambda, where each piece of work triggers and bills the next. Every second of video forced state to jump between those distributed pieces, and the fees for the jumps outran the value of the work itself. One service on shared compute did the same job for less than a tenth of the cost, and it handled thousands of streams [3].

I read the three accounts side by side before I trusted the pattern, because one case study is an anecdote and three is a rule. The rule is headcount. When the team is smaller than the estate, the estate stops paying for itself. That matches the standing position on this desk: microservices solve organizational scaling problems, not engineering problems, and monoliths with clean module boundaries win until you have hundreds of engineers.

This fold has a mirror, and the mirror is not free either. Splitting a monolith carries its own measured premium, and it pays only where the debt grows faster than that premium [see: Splitting a monolith has its own price](/monolith-split-price-the-premium/).

## By the numbers

- **More than 90%** — the drop in Prime Video's monitoring-service cost after the team moved it from distributed serverless parts into one monolithic service [3].
- **More than 140** — the services Segment merged into a single service after calling the management overhead a huge tax [1].
- **32 to 46** — Segment's shared-library improvements per year, before the fold and one year after it [2].
- **9** — the primary web servers behind Stack Overflow's one multi-tenant app, as of the 2016 architecture edition [4].
- **500,000** — the concurrent browser connections that same single app held open at peak [5].

<!-- tactical-insight -->

## What I'd watch:

The teams that fold well treat it as a budgeting choice, not an architecture debate. What I am watching, in each new account of a fold, is three levers — and so far they have decided the outcome more than any design diagram did.

The first lever is team size against service count. A service needs an owner with time. When the count of services runs ahead of the count of engineers, each service gets a fraction of an owner, and the fraction shows up as slow fixes. The desk's own field notes record one org running dozens of services on a mid-sized team: onboarding took weeks, and folding into a couple of modular monoliths brought deploys from days down to minutes.

The second lever is where the cost sits. Prime Video's waste was not the work itself — it was the price of moving state between distributed pieces every second of video [3]. The seams that charge rent are the seams worth closing first.

The third lever is what the fold costs you. Segment merged 120 unique dependencies into one version per dependency and called that step messy [1]. Caches also run colder after a fold: the small service that kept its control-plane data hot in memory now shares one process pool with thousands of workers, so each worker holds a thinner slice of the cache and misses more often [1]. Budget re-test time for both effects before you promise a date.

One place monoliths still lose: fleets with genuinely separate scaling needs, or wild swings between units. Stack Overflow's single app works because the estate is stable and one team knows it deeply [4].

<!-- nuanced-takeaway -->

## The catch

I keep coming back to the shape of the work in each case, because the fold is not free money.

Prime Video's watcher was compute-heavy with tiny pieces of state moving between parts — the exact shape that pays for merging [3]. Segment chose slower, riskier deploys of one big service in exchange for killing coordination overhead, and it spent real effort on tests to earn that trade [1]. Stack Overflow's fleet figures date to 2016; the point is the design, not the current server count [4].

The failure mode of a fold is not cost. It is ownership. One app that six teams must change on the same day rebuilds the queue the split was meant to remove. The rule that survives all three cases is narrower than "monoliths win": count the engineers, count the services, and fold until each service has a whole owner again.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Azure's Bad 40 Hours" -> /azure-control-plane-single-point-of-failure/ [same site (aichieve.net); same category; topical overlap: service, single] Link "Azure's Bad 40 Hours" in the section where the article touches service, single. -->
<!-- internal-link hint: "Your 90-Day Key: Still Live" -> /your-90-day-key-is-two-live-keys/ [same site (aichieve.net); same category; topical overlap: service] Link "Your 90-Day Key: Still Live" in the section where the article touches service. -->
<!-- internal-link hint: "Your Approval Gate Kills 20%" -> /your-approval-gate-kills-20/ [same site (aichieve.net); same category; topical overlap: cost] Link "Your Approval Gate Kills 20%" in the section where the article touches cost. -->
## Related reading

- [Azure's Bad 40 Hours](/azure-control-plane-single-point-of-failure/) — more on Mental Models & Strategy
- [Your 90-Day Key: Still Live](/your-90-day-key-is-two-live-keys/) — more on Mental Models & Strategy
- [Your Approval Gate Kills 20%](/your-approval-gate-kills-20/) — more on Mental Models & Strategy
<!-- internal-links:end -->

## Sources
- [1] Segment, "Goodbye Microservices" (2018) — https://segment.com/blog/goodbye-microservices/
- [2] Segment, "Goodbye Microservices" (2018, shared-library velocity) — https://segment.com/blog/goodbye-microservices/
- [3] Prime Video Tech, "Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%" (May 2023, archived snapshot) — https://web.archive.org/web/2023/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90
- [4] Nick Craver, "Stack Overflow: The Architecture – 2016 Edition" (February 2016) — https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/
- [5] Nick Craver, same edition, peak connection load — https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/
