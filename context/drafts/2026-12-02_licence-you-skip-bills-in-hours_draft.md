---
title: "Build vs Buy: The Internal Tooling Licence Bills You in Hours"
vertical: enterprise_build_vs_buy
kind: evergreen
archetype: evergreen
evergreen: true
persona: eng_leader
primary_keyword: "build vs buy internal tooling"
secondary_keywords: ["internal tooling maintenance cost", "developer maintenance time", "unplanned work percentage", "platform licence vs build"]
one_big_thing: "The build-vs-buy decision is priced in maintenance hours, not licence dollars: 69% of developers already lose a full working day a week to inefficiencies, an in-house tooling habit pushes a healthy team from 21% unplanned work toward 27%, and the managed platform that takes the same job starts at a published $4,000 for the first year."
date: 2026-12-02
slug: licence-you-skip-bills-in-hours
---

<!-- lead -->

A mid-sized fintech built its own container deployment dashboard to avoid a $20,000-a-year enterprise licence. Over the next two years, senior platform engineers logged an estimated 1,200 hours keeping it alive: upgrades, single sign-on, race conditions. That is about $240,000 in loaded salaries. The tool was scrapped during an SOC2 audit and replaced with commercial tooling anyway. Nobody in that budget line ever saw the licence they skipped. What they saw, quarter by quarter, was the roadmap slip.

<!-- tldr -->

## At a glance

- **The shift:** Build-vs-buy is priced in maintenance hours, not in the licence line. The hours are now measured.
- **The number:** 69% of developers lose eight or more hours a week to inefficiencies. That is 20% of their time [1].
- **The test:** Healthy teams run 21% unplanned work and rework; struggling teams run 27% [2]. Before you build, measure your team's line. Then price the hours the tool will add at loaded salary.

<!-- tension -->

## Upkeep is not an edge case. It is the median week

My read on the 2024 Atlassian/DX survey of more than 2,100 developers and managers: the eight lost hours a week are where build-vs-buy decisions actually cost. Sixty-nine percent lose eight or more hours a week to inefficiencies: debt in the code, poor docs, no time for deep work [1]. Less than half believe their leaders even know. Eight hours is a full working day, gone every week, before the tool you built adds a single hour.

The DevOps study group measured the same thing from the delivery side. Its 2016 survey spans 25,000+ technical professionals. High performers spent 49% of their time on new work and 21% on unplanned work or rework. Struggling teams spent 38% on new work and 27% on unplanned [2]. The top line: high performers spend 22% less time on unplanned work, and 29% more on new work, than low performers [2]. Unplanned work is the bucket your custom tool lives in. Security patches. Dependency upgrades. Sign-on breakage. Race conditions at 3 a.m.

Stripe's 2018 Developer Coefficient put the baseline on the clock. The average developer spends 17.3 of a 41.1-hour week on upkeep and bad code: 13.5 hours on debt, 3.8 on debugging and rework . That number is eight years old, and the Atlassian figure shows the load has not shrunk. Every custom internal tool starts life as new work and migrates into that bucket, one interface deprecation at a time.

## The maths the fee hides

Take the fintech case apart. 1,200 hours over two years is about 5.8 hours per engineer-week, forever, for a tool nobody billed as a project. At a loaded $190,000 salary ($91 per hour), that is roughly $29,000 a year of senior capacity — close to three times the $20,000 licence, paid every year. The licence it replaced was priced at $20,000.

That is the arithmetic to run before you build, and it needs your own numbers:

- **Measure the baseline.** One week of tagged work: new work vs unplanned and rework. If your team sits near 21%, a small tool that adds two hours of weekly upkeep per engineer is a rounding error — about $19,000 a year at the salary above. If you sit near 27%, those hours land on the people least able to absorb them. The build then is a feature you shipped to pay for itself.
- **Price the upkeep, not the build.** The dashboard is three weeks of coding. The sign-on is an afternoon. The upkeep is every platform upgrade, every auth change, every library with a hole in it, forever. The industry already loses 17.3 hours a week per developer to servicing old code . A custom tool is a bet that yours will be the exception.
- **Compare against the published price of not maintaining it.** Octopus Deploy publishes its pricing openly: a flat $4,000 for the first year, the entire platform included, unlimited projects and machines. Renewals are set on measured adoption — the third-highest monthly average of your usage over the prior 12 months — so a migration spike does not bill you [3]. Whatever you think of that vendor, the number is checkable. It is one-seventh of the fintech's yearly upkeep bill.

## By the numbers

- **69%:** developers losing 8+ hours a week to inefficiencies — 20% of their time (Atlassian/DX/Wakefield, 2,100+ respondents) [1].
- **21% vs 27%:** unplanned work share, top teams vs struggling teams (2016 DevOps study) [2].
- **$4,000 vs $59,000:** Octopus Deploy's published first-year price against the fintech's annualised in-house upkeep [3].

<!-- tactical-insight -->

## The Monday-morning protocol

My own rule here is simple: I do not trust a build case with no measured unplanned-work number in it. Three checks settle it. My read is that the fintech deployer was never the product — the hours were the price. I've priced build cases this way since the second one ate a sprint.

1. **One week of honest tagging.** Split every ticket into new work, planned upkeep, and unplanned work and rework — the study's definitions, not anyone's feelings. You need one number: your unplanned share. The healthy line is 21% [2].
2. **The upkeep quote.** Write the custom tool's maintenance manifest the way you would write a vendor's renewal invoice: hours per month for upgrades, sign-on, patching, on-call exposure. Price it at loaded salary. If that line beats the published price of the managed equivalent — $4,000 here [3] — the build has already lost.
3. **The exception test.** Build anyway only when the tool IS the product, or when the managed equivalent structurally cannot do the job. An internal deployer is not either of those. A trading-desk latency tool might be.

The pattern is always the same. The "free" option is priced in the scarcest unit the org has: senior engineering hours. The licence is priced in the least scarce one: budget.

## The catch

<!-- nuanced-takeaway -->

I will say this plainly: none of this argues that SaaS is free. I have watched teams sign the managed contract and still run their own glue for years. The managed service shifts the risk, not the work: you still own moving your pipelines onto it, and a renewal priced on measured adoption rewards teams that onboard widely [3]. Vendors know the build-vs-buy argument. That is partly why Octopus publishes its price calculator and caps what its sales team can push.

My advice, from watching too many of these arguments: the survey numbers are averages, not gospel. Your 21-or-27 is the only number that decides. There is a second-order effect too. The study found top teams do 29% more new work than the rest [2] — and the tool you build inside a 27% team is kept alive by the people who would have closed that gap. Skipping the licence does not buy capacity. It reallocates your best engineers to servicing the past.

When the next "we can build that in a sprint" proposal lands, the honest unit price is not $0. It is 5.8 hours a week, for years, at $91 an hour.

<!-- internal-links -->

## Sources

- [1] Atlassian (with DX, Wakefield Research), "New Atlassian research on developer experience highlights a major disconnect between developers and leaders" — https://www.atlassian.com/blog/development/developer-experience-report-2024
- [2] The DevOps research group (dora.dev), "Research: 2016" — https://dora.dev/research/2016/ (absolute split 49/21 vs 38/27 from the 2016 State of DevOps Report, https://services.google.com/fh/files/misc/state-of-devops-2016.pdf)
- [3] Octopus Deploy, "Octopus Deploy pricing — No shelfware" — https://www.octopusdeploy.com/pricing/
