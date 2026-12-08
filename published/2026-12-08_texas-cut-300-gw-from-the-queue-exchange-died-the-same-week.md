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
image_path: "context/assets/illustrations/texas-cut-300-gw-from-the-queue-exchange-died-the-same-week/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_alt: "Texas Cut 300 GW, Exchange Died. A high-voltage substation's transformer banks and gantries split against a receding data-hall server rack"
image_caption: "Texas Cut 300 GW, Exchange Died: Two November queues drowned in unchecked bulk — only one had an auditor."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
Two queues broke in the same November week, after both systems took in more demand than anyone could check. Only one had an auditor. On 5 November, the Texas utility Oncor said its queue of large power asks held 795 filings — about 293 gigawatts (GW) of it from data centers, against a record peak of 33.3. That is 8.8 times the peak [1]. On 16 November, the Texas grid operator said it had shut out more than 350 asks worth over 300 GW, and kept about 200 worth 66.4 [2]. The same day, Microsoft's own report on the Exchange Online outage named the killer: routine upkeep moved traffic, exposed a latent bug, and a queue of requests grew until the servers could not take any more work [3].

<!-- tldr -->
## At a glance
This piece pairs two November failures: Texas purging over 300 gigawatts of unverified data-center power asks, and Exchange Online going dark when its own request queue outgrew the servers. It argues that un-audited bulk, not shortage, is the risk — for IT operations leaders planning capacity.

<!-- tension -->
## A queue is not a plan

A gigawatt is what a large power plant puts out. The Texas queue asks for 293 of them, for data centers alone. The most the grid has ever carried at once is 33.3 [1]. Oncor says it plainly: these asks are not load that will necessarily be built [1].

So the utilities now charge for the ask. Oncor holds about $6 billion of customer deposits, $2 billion tied to the new audit [1]. The audit covers any load of 75 megawatts (MW) or more — roughly a small town's worth of demand in one filing. About 45 GW of the filings at Oncor went through that gate this fall; 24 were rated as base load, 21 as still under study [1]. The rest of the queue did not wait for the verdict. On 16 November the grid operator shut out more than 350 asks worth over 300 GW, kept about 200 worth 66.4, and left nearly 170 still waiting [2].

I read those two numbers side by side twice before the shape of them landed. The grid is not building for 293 GW. It is checking whether 293 GW exists — and refusing most of it on the way to an answer.

## What the operator does next

The decision date is 10 December, when the operator files verification and community-impact reports on the loads still in line [2]. That filing decides which of the kept 66.4 GW "passed" the audit. If most of it fails, the purge grows. If most of it passes, the five-year build plan — which grows about 20% [1] — has real demand behind it, and the deposits become the price of a genuine grid connection rather than a parking fee.

What I am watching is the pass rate, because it settles the bet. The operator has already shown it will refuse bulk before trusting it; the December reports say whether what survived the refusal was worth keeping.

## The same failure, inside your own stack

Now read Microsoft's own words on the Exchange Online outage, quoted on an operator mailing list on 16 November [3]:

> "traffic shifts during standard network maintenance and upgrades exposed a latent bug causing a rapidly increasing number of requests to queue for processing. As this accumulated, the affected servers exhausted their available processing capacity and could no longer accept new connections, resulting in widespread service access failures."

Lay the chain out and it is short. Routine upkeep moved traffic, which exposed a latent bug, which made requests queue faster than the servers could drain them, which exhausted the servers, which stopped accepting connections [3]. Nothing broke. No disk, no link, no chip. The system did what it was built to do — take every connection — and the backlog ate it.

That is the Exchange version of 293 GW against a 33.3 peak. The queue grew faster than anything behind it could check it. The grid is learning to refuse bulk first: deposits, audits, a purge. The mail service had no such gate, and the backlog killed it. A connection queue is like a waiting room with no door policy — fine until everyone arrives at once, and then nobody gets served.

<!-- nuanced-takeaway -->
## The catch

The grid leg is not settled. The 10 December reports are still pending, so the purge is a bet the regulator is making, not a verdict [2]. My reading, held loosely: the Texas numbers will hold up roughly as cut, because the deposits and the audit gate were designed to make paper demand expensive before it was ever counted as real. But the software leg has no such date. Nothing in most stacks refuses bulk by default — every connection, every automated change, every request the system's own upkeep generates gets admitted, and the Exchange chain can run again anywhere the queue outgrows what drains it — the same gap behind [68 loops your runtime never stopped](/agent-loop-bound-not-a-budget/). Count what you admit, not what you receive.

<!-- By the numbers -->
## What each queue held

| | The power queue | The software queue |
|---|---|---|
| What was asked for | 293 GW of data-center load [1] | every connection the traffic made [3] |
| What the system could check | a 33.3-GW peak [1] | server work-off rate [3] |
| What refused bulk | the audit gate: 350+ asks cut, 66.4 kept [2] | nothing — the queue grew until servers drained [3] |
| Price of the ask | $6B in deposits, $2B tied to the audit [1] | a global mail outage [3] |

- 8.8×: the Texas ask queue against the record peak [1].
- Over 300 GW cut, 66.4 kept: what the purge did [2].

## Sources
- [1] Oncor Q3 2026 results (queue, peak, deposit and audit-gate figures), reported 2026-11-05 — https://datacenterfeed.com/article/oncor-q3-293-gw-data-center-queue-record-peak-capital-plan-november-2026
- [2] Latitude Media, "Texas data centers are staring down a December limbo," 2026-11-16 (purge figures; 10 December filing date) — https://www.latitudemedia.com/news/texas-data-centers-are-staring-down-a-december-limbo/
- [3] Microsoft Exchange Online preliminary report (EX1550543 / MO1550821) quoted in NANOG, 2026-11-16 — https://seclists.org/nanog/2026/Nov/92

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your Check Sees 0.086ms, Not 40" -> /your-check-sees-0086ms-not-40/ [same site (aichieve.net); same category; topical overlap: check, exchange] Link "Your Check Sees 0.086ms, Not 40" in the section where the article touches check, exchange. -->
<!-- internal-link hint: "Agentic AI Adoption Soars, But Profits Stall in 2026" -> /agentic-ai-adoption-soars-but-profits-stall-in-2026/ [same site (aichieve.net); same category; topical overlap: systems] Link "Agentic AI Adoption Soars, But Profits Stall in 2026" in the section where the article touches systems. -->
<!-- internal-link hint: "Every Check Bills Your 5-Hour Window" -> /duet-bills-your-five-hour-window/ [same site (aichieve.net); same category; topical overlap: check] Link "Every Check Bills Your 5-Hour Window" in the section where the article touches check. -->
## Related reading

- [Your Check Sees 0.086ms, Not 40](/your-check-sees-0086ms-not-40/)
- [Agentic AI Adoption Soars, But Profits Stall in 2026](/agentic-ai-adoption-soars-but-profits-stall-in-2026/)
- [Every Check Bills Your 5-Hour Window](/duet-bills-your-five-hour-window/)
<!-- internal-links:end -->
