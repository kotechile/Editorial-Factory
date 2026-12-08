---
title: "Texas Cut 300 GW From the Queue. Exchange Died the Same Week."
vertical: nhil_infrastructure_ops
meta_title: "Texas Cut 300 GW From the Queue. Exchange Died the Same Week."
meta_description: "The Texas grid operator shut out more than 300 gigawatts of data-center power asks, and Microsoft's own report shows Exchange Online failed when routine upkeep filled a queue faster than servers could drain it. Both failures are bulk that was never admitted."
primary_keyword: data center interconnection queue
secondary_keywords: [Batch Zero audit, admission control, queue exhaustion, capacity planning]
kind: news
persona: it_ops_leader
one_big_thing: "A power queue of 293 gigawatts against a 33.3-gigawatt peak, and a software queue that ate a global mail service the same week: un-audited bulk is the failure mode, and refusing it is the fix on both sides."
date: 2026-12-08
slug: texas-cut-300-gw-from-the-queue-exchange-died-the-same-week
synthesis: true
sources:
  - https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026
  - https://www.latitudemedia.com/news/texas-data-centers-are-staring-down-a-december-limbo/
  - https://seclists.org/nanog/2026/Nov/92
---

<!-- lead -->
Two queues broke in one November week. Only one had an auditor. On 5 November, the Texas utility Oncor said its queue of large power asks held 795 filings — about 293 gigawatts (GW) of it from data centers, against a record peak of 33.3. That is 8.8 times the peak [1]. On 16 November, the Texas grid operator said it had shut out more than 350 asks worth over 300 GW, and kept about 200 worth 66.4 [2]. The same day, Microsoft's own report on the Exchange Online outage named the killer: routine upkeep moved traffic, exposed a latent bug, and a queue of requests grew until the servers could not take any more work [3].

<!-- tldr -->
## At a glance
Two systems took in more than they could check. The grid now charges for bulk and checks it first: deposits, audits, a purge. The software that runs a global mail service did not, and died of its backlog.

<!-- body -->
## A queue is not a plan

A GW is what a large power plant puts out. The Texas queue asks for 293 of them for data centers. The peak ever hit is 33.3 [1]. Oncor says it plainly: these asks are not load that will necessarily be built [1].

So the utilities now charge for the ask. Oncor holds about $6 billion of customer deposits, $2 billion tied to the new audit [1]. The audit is live. On 10 December the operator files the reports that say which sites passed [2]. So far the purge is the story: more than 350 asks cut, over 300 GW gone, 66.4 kept, and nearly 170 still waiting [2].

Note what the audit is not. It is not red tape. It is the check that stops planners from building a grid for demand that does not exist.

## What the grid operators are doing next

The operator has set a 10 December date to file its check reports on every big load in the queue [2]. Its build plan for the next five years grows about 20% [1]. The deposit is the price of the ask. The audit covers any load of 75 megawatts (MW) or more. About 45 GW of the filings at Oncor went through that gate this fall; 24 were rated as base load, 21 as still under study [1]. What comes after 10 December is open. The deposit price and the 20% build plan are how the queue becomes a bill for real demand; if most of the kept 66.4 GW fails the audit, the purge grows.

## The same failure, inside your own stack

Now read Microsoft's own words on Exchange Online, quoted on an operator list on 16 November [3]:

> "traffic shifts during standard network maintenance and upgrades exposed a latent bug causing a rapidly increasing number of requests to queue for processing. As this accumulated, the affected servers exhausted their available processing capacity and could no longer accept new connections, resulting in widespread service access failures."

Nothing broke. No disk, no link, no chip. The system did what it was built to do — take connections — and the queue grew faster than the servers could work it off. The trigger was the system's own routine upkeep.

I read that as the Exchange version of 293 against a 33.3 peak. The queue grew faster than anything behind it could check it. The grid is learning to refuse bulk first. The mail service did not, and the backlog ate it.

## The catch

The grid leg is not settled. The audits are pending and 10 December decides them, so the purge is a bet the regulator is making, not a verdict. What I'd watch: how much of the kept 66.4 GW survives, and whether the Exchange chain — upkeep moved traffic, bug exposed, queue grew, servers drained — shows up again in your own stack, where nothing refuses bulk by default. Count what you admit, not what you receive.

<!-- By the numbers -->
- 8.8×: the Texas data-center ask queue (293 GW) against the record peak of 33.3 [1].
- Over 300 GW cut, 66.4 kept: what the purge did to the queue [2].
- $6B: customer deposits held against the asks, $2B of it tied to the audit [1].

<!-- sources -->
## Sources
[1] Oncor Q3 2026 results (queue, peak, deposit and audit-gate figures), reported 2026-11-05 — https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026
[2] Latitude Media, "Texas data centers are staring down a December limbo," 2026-11-16 (purge figures; 10 December filing date) — https://www.latitudemedia.com/news/texas-data-centers-are-staring-down-a-december-limbo/
[3] Microsoft Exchange Online preliminary report (EX1550543 / MO1550821) quoted in NANOG, 2026-11-16 — https://seclists.org/nanog/2026/Nov/92

<!-- internal-links -->
