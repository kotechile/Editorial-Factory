---
title: "Build Vs Buy Internal Tooling: The Licence You Skip Bills You in Hours"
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

This article prices the build-vs-buy call for internal tooling in maintenance hours rather than licence dollars. It concerns engineering leaders weighing a custom build against a managed platform, and it argues the hours are now measurable — and usually larger than the fee.

<!-- tension -->

## Upkeep is the median week, not an edge case

The evidence for that pricing starts with the developers themselves. Atlassian, with the analytics firm DX and Wakefield Research, surveyed more than 2,100 developers and managers worldwide in 2024, and the headline is blunt: 69% of developers lose eight or more hours a week to inefficiencies [1]. That is 20% of their time [1] — a full working day, gone every week, before any tool you built adds a single hour. Less than half of the respondents believe their leaders even know.

The delivery-side research measures the same drain from a different angle. The DevOps research group's 2016 survey spans 25,000+ technical professionals, and it splits teams by how their week is spent [2]. High performers spent 49% of their time on new work and 21% on unplanned work or rework [2]. Struggling teams spent 38% on new work and 27% on unplanned [2]. The top line: high performers spend 22% less time on unplanned work, and 29% more on new work, than low performers [2]. Unplanned work is the bucket where your custom tool lives — security patches, dependency upgrades, sign-on breakage, race conditions at 3 a.m.

Stripe's 2018 Developer Coefficient put the baseline on the clock. The average developer spends 17.3 of a 41.1-hour week on upkeep and bad code: 13.5 hours on debt, 3.8 on debugging and rework [4]. That number is eight years old, and the Atlassian figure shows the load has not shrunk. Every custom internal tool starts life as new work and migrates into that bucket, one interface deprecation at a time.

## The arithmetic the fee hides

Now take the fintech case apart, because the survey numbers give it a unit price. 1,200 hours over two years is about 5.8 hours per engineer-week, forever, for a tool nobody billed as a project. At a loaded $190,000 salary ($91 per hour), that is roughly $29,000 a year of senior capacity — close to three times the $20,000 licence, paid every year. I read that comparison three times before accepting it, because the licence it replaced was priced at $20,000, and the upkeep still tripled it.

The comparison on the buy side is published, which is the part that surprises people. Octopus Deploy publishes its pricing openly: a flat $4,000 for the first year, the entire platform included, unlimited projects and machines [3]. Renewals are set on measured adoption — the third-highest monthly average of your usage over the prior 12 months — so a migration spike does not bill you [3]. Whatever you think of that vendor, the number is checkable. It is one-seventh of the fintech's annualised in-house upkeep, which works out to $59,000 a year against the platform's $4,000 first-year price [3].

## By the numbers

- 69% of developers lose eight or more hours a week to inefficiencies — 20% of their time [1].
- Top teams run 21% unplanned work and rework; struggling teams run 27% [2].
- Octopus Deploy's published first-year price is $4,000 against the fintech's $59,000 annualised upkeep [3].

<!-- tactical-insight -->

## What the people closest to the decision actually do

The engineers I know who make this call well do not start from the build estimate or the vendor deck. They start from one measured number, and I have priced build cases this way since the second one ate a sprint. Three checks settle it.

First, one week of honest tagging. Split every ticket into new work, planned upkeep, and unplanned work and rework — the study's definitions, not anyone's feelings. You need one number: your unplanned share. The healthy line is 21% [2]. If your team sits near 21%, a small tool that adds two hours of weekly upkeep per engineer is a rounding error — about $19,000 a year at the salary above. If you sit near 27%, those hours land on the people least able to absorb them.

Second, the upkeep quote. Write the custom tool's maintenance manifest the way you would write a vendor's renewal invoice: hours per month for upgrades, sign-on, patching, on-call exposure, priced at loaded salary. If that line beats the published price of the managed equivalent — $4,000 here [3] — the build has already lost. The dashboard is three weeks of coding; the upkeep is every platform upgrade, every auth change, every library with a hole in it, forever.

Third, the exception test. Build anyway only when the tool is the product, or when the managed equivalent structurally cannot do the job. An internal deployer is neither. A trading-desk latency tool might be.

The pattern is always the same. The "free" option is priced in the scarcest unit the organisation has: senior engineering hours. The licence is priced in the least scarce one: budget.

<!-- nuanced-takeaway -->

## The catch

None of this argues that managed software is free, and I want to be careful not to oversell it. Teams sign the contract and still run their own glue for years. The managed service shifts the risk, not the work: you still own moving your pipelines onto it, and a renewal priced on measured adoption rewards teams that onboard widely [3]. Vendors know the build-vs-buy argument well — it is partly why Octopus publishes its price calculator and caps what its sales team can push.

Treat the survey numbers as aggregates, not gospel. Your 21-or-27 is the only number that decides. There is a second-order effect too. The study found top teams do 29% more new work than the rest [2] — and the tool you build inside a 27% team is kept alive by the people who would have closed that gap. Skipping the licence does not buy capacity. It reallocates your best engineers to servicing the past.

When the next "we can build that in a sprint" proposal lands, the honest unit price is not $0. It is 5.8 hours a week, for years, at $91 an hour.

## Sources

- [1] Atlassian (with DX, Wakefield Research), "New Atlassian research on developer experience highlights a major disconnect between developers and leaders" — https://www.atlassian.com/blog/development/developer-experience-report-2024
- [2] The DevOps research group (dora.dev), "Research: 2016" — https://dora.dev/research/2016/ (absolute split 49/21 vs 38/27 from the 2016 State of DevOps Report, https://services.google.com/fh/files/misc/state-of-devops-2016.pdf)
- [3] Octopus Deploy, "Octopus Deploy pricing — No shelfware" — https://www.octopusdeploy.com/pricing/
- [4] Stripe, "The Developer Coefficient" (September 2018) — https://stripe.com/files/reports/the-developer-coefficient.pdf
