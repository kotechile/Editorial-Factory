---
title: "Data Center Interconnection Queue: Texas Cut 300 GW From the Queue. Exchange Died the Same Week."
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
Two queues broke in the same November week, and only one of them had an auditor. In Texas, the auditor won: more than 300 gigawatts of data-center power requests were thrown out of the line. Inside Microsoft, there was no auditor, and a backlog of un-checked requests ate a global mail service. The failure mode is the same in both places — bulk that was counted but never admitted.

<!-- tldr -->
## At a glance
One November week gave the same lesson twice. Texas's grid operator purged more than 300 gigawatts of unverified data-center power requests while charging deposits to hold a place in line. Microsoft's own report shows Exchange Online failing worldwide because its request queue grew until the servers behind it gave out.

<!-- body -->
## Two queues, one failure

The dates land in a tight order. On 5 November 2026, the Texas utility Oncor reported its queue of large power requests: 795 filings, about 293 gigawatts (GW) of them from data centers — a gigawatt being the output of a large power plant — against a record grid peak of 33.3 [1]. That ask is 8.8 times the peak [1]. Eleven days later, on 16 November, the state's grid operator, ERCOT (the body that runs the Texas power grid), announced the purge: more than 350 requests worth over 300 GW shut out, about 200 worth 66.4 GW kept, and nearly 170 GW still waiting [2]. The same day, a Microsoft report on the Exchange Online outage surfaced, and I read it twice before accepting that nothing had broken [3]. On 10 December, ERCOT files the reports that decide which kept projects actually passed its audit [2].

The Microsoft report (incident EX1550543 / MO1550821, quoted on an operator mailing list) says it in the company's own words:

> "traffic shifts during standard network maintenance and upgrades exposed a latent bug causing a rapidly increasing number of requests to queue for processing. As this accumulated, the affected servers exhausted their available processing capacity and could no longer accept new connections, resulting in widespread service access failures."

Follow the chain. Routine maintenance shifted traffic, which exposed a latent bug, which made requests queue up, which exhausted the servers' processing capacity, which stopped new connections worldwide [3]. No disk failed, no link went down, no chip burned. The system did exactly what it was built to do — accept work — and the work piled up faster than anything behind it could verify or drain it. That is the software version of 293 GW asked against a 33.3 GW peak. My reading, held loosely: the two events are not a coincidence of timing but the same defect wearing two uniforms — demand recorded faster than it can be checked.

## What the grid is doing about it

ERCOT's answer is admission control — checking bulk before trusting it, the way a doorman checks a guest list instead of letting the room fill. The audit covers any load of 75 megawatts (MW) or more, and 75 MW is roughly a small town's entire draw [2]. Oncor holds about $6 billion of customer deposits against the asks, $2 billion of it tied to the audit [1]. The deposit is the price of asking: put up money, and your request stays in line while it gets checked.

The gate is already working through the pile. About 45 GW of the filings at Oncor went through it this fall; 24 GW were rated as base load — power the grid treats as always-on — and 21 GW as still under study [1]. Behind the queue, Oncor's build plan for the next five years grows about 20% [1]. What I am watching is the 10 December filing: if most of the kept 66.4 GW survives the audit, the queue stops being a wish list and becomes a priced, verified order book. If it does not, the purge grows, and the grid's five-year plan chases demand that was never real.

<!-- By the numbers -->
## By the numbers
- 8.8×: the Texas data-center ask (293 GW) against the record peak of 33.3 GW [1].
- Over 300 GW cut and 66.4 GW kept: the purge ERCOT announced on 16 November [2].
- $6B: customer deposits Oncor holds, with $2B tied to the audit [1].

## The catch

Here is the uncomfortable half. Texas can refuse bulk because it built an auditor — deposits, a 75 MW threshold, a December review — and the physics of the grid forced that discipline on it. Software has no such forcing function. The Exchange outage was triggered by the system's own routine maintenance, not by an attack or a spike from outside [3]. A stack that admits every request its own operation generates, with no deposit and no audit gate, will one day drain itself on a queue nobody checked — the same death, minus the doorman. The lesson is not that queues are bad. It is that a queue is unpriced risk until something verifies what is in it. Count what you admit, not what you receive, or the backlog will do the counting for you.

## Sources
- [1] Oncor Q3 2026 results (queue, peak, deposit and audit-gate figures), reported 2026-11-05 — https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026
- [2] Latitude Media, "Texas data centers are staring down a December limbo," 2026-11-16 (purge figures; 10 December filing date) — https://www.latitudemedia.com/news/texas-data-centers-are-staring-down-a-december-limbo/
- [3] Microsoft Exchange Online preliminary report (EX1550543 / MO1550821) quoted in NANOG, 2026-11-16 — https://seclists.org/nanog/2026/Nov/92

<!-- internal-links -->
