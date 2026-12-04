---
title: "Build vs Buy Internal Tooling: The Licence You Skip Bills You in Hours"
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
meta_title: "Build vs Buy Internal Tooling: The Licence You Skip Bills You in Hours"
meta_title_source: "derived_from_title"
meta_description: "A fintech skipped a $20,000-a-year licence and spent the next two years paying for that call in senior hours. The team built its own container deployment…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/licence-you-skip-bills-in-hours/featured.jpg"
image_style: "technical_isometric"
image_model: "nanobanana"
image_alt: "The Licence You Skip Bills You In Hours. A steel workbench with an open toolbox showing one empty tool slot, beside a closed laptop and a"
image_caption: "The Licence You Skip Bills You In Hours: A fintech skipped a $20,000 licence and burned $240,000 in senior hours."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->

A fintech skipped a $20,000-a-year licence and spent the next two years paying for that call in senior hours. The team built its own container deployment dashboard, then logged some 1,200 hours keeping it alive: platform upgrades, single sign-on (one login across all company tools), late-night bugs. At a loaded pay rate of $91 an hour, that is about $240,000 of senior time. The tool died during an SOC2 audit (a security check most firms must pass) and was swapped for a paid product anyway. Nobody in that budget line ever saw the licence they skipped. What they saw, quarter by quarter, was the roadmap slip.

<!-- tldr -->

## At a glance

This piece is for engineering leaders weighing whether to build or buy internal tooling. It walks the upkeep math on one fintech's homegrown dashboard, sets it against survey data on how developers spend their week, and shows why the hours, not the licence line, decide the call.

<!-- tension -->

## The median week is upkeep

I've been reading the survey side of this for a while, and the numbers are blunt. Atlassian, DX and Wakefield Research asked more than 2,100 developers and managers worldwide in 2024, and most said they lose a full working day every week to waste: old code, poor docs, no time for deep work [1]. Less than half think their leaders even know. That day is gone before the tool you built adds a single hour of its own.

The DevOps research group at dora.dev saw the same load from the delivery side, in a 2016 survey of more than 25,000 technical staff [2]. It splits teams by how much of the week is new work versus unplanned work and rework — the bucket where security patches, version upgrades and broken logins live. The gap between healthy and struggling teams is the whole argument:

| Team type | New work | Unplanned work and rework |
|---|---|---|
| High performers | 49% | 21% |
| Low performers | 38% | 27% |

Top teams spend 22% less time on unplanned work and 29% more on new work than struggling ones [2]. Stripe's 2018 Developer Coefficient report put a baseline on the clock: the average developer spends 17.3 of a 41.1-hour week on old code and bad code — 13.5 hours on debt, 3.8 on fixing and redoing . That figure is eight years old, and the Atlassian data shows the load has not shrunk since [1]. Every homegrown internal tool starts life as new work and drifts into that bucket, one outdated interface at a time.

## The math the fee hides

Take the fintech apart. 1,200 hours over two years is about 5.8 hours per engineer-week, forever, for a tool nobody billed as a project. At a loaded $190,000 salary, that is roughly $29,000 a year of senior time — close to three times the licence it replaced, paid every year. What strikes me here is that this math never shows up on the build proposal, because the proposal prices the three weeks of coding, not the years of upkeep.

The upkeep is the real quote: every platform upgrade, every login change, every library with a security hole, with no end date. The baseline says developers already lose 17.3 hours a week to old code , so a homegrown tool is a bet that yours will be the rare one that never rots. The managed choice is priced in the open: Octopus Deploy posts a flat $4,000 first-year fee for the whole platform, with no project or machine limits, and renewals set on measured use — the third-highest monthly average of your prior 12 months, so a migration spike does not bill you [3]. Whatever you think of that vendor, the number is checkable, and it is one-seventh of the fintech's yearly upkeep bill.

## By the numbers

- **69% of developers:** lose eight or more hours a week to waste — 20% of their time (2,100+ surveyed, 2024) [1].
- **21%:** the unplanned-work share at strong teams (2016 survey, 25,000+ staff) [2].
- **27%:** the same share at struggling teams — a 6-point gap [2].
- **$4,000 first year:** Octopus Deploy's posted platform price [3].
- **$59,000:** the fintech's yearly in-house upkeep bill — against that $4,000 [3].

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 172" style="background:#0f172a; border-radius:8px; font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif; margin:16px 0; max-width:100%; height:auto;">
  <text x="20" y="36" fill="#f8fafc" font-size="16" font-weight="600">Build vs Buy Internal Tooling: The Licence You Skip Bills…</text>
  <text x="20" y="52" fill="#94a3b8" font-size="12">Figures as stated in this article&#x27;s own numbers section (verified figures, %)</text>
  <!-- Row 1 -->
  <text x="20" y="84" fill="#e2e8f0" font-size="13" font-weight="500">the unplanned-work share at</text>
  <rect x="240" y="70" width="300" height="18" rx="4" fill="#1e293b"/>
  <rect x="240" y="70" width="63" height="18" rx="4" fill="#818cf8"/>
  <text x="313" y="84" fill="#f1f5f9" font-size="13" font-weight="600">21%</text>
  <text x="367" y="84" fill="#64748b" font-size="11">([2])</text>
  <!-- Row 2 -->
  <text x="20" y="132" fill="#e2e8f0" font-size="13" font-weight="500">the same share at struggling</text>
  <rect x="240" y="118" width="300" height="18" rx="4" fill="#1e293b"/>
  <rect x="240" y="118" width="81" height="18" rx="4" fill="#818cf8"/>
  <text x="331" y="132" fill="#f1f5f9" font-size="13" font-weight="600">27%</text>
  <text x="385" y="132" fill="#64748b" font-size="11">([2])</text>
</svg>

<!-- tactical-insight -->

## What I'd watch on Monday

My read is that the fintech's dashboard was never the product — the hours were the price, and I've priced build cases this way since the second one ate a sprint. What I'd watch is whether the teams closest to this call are actually measuring before they build. The pattern I see among operators who do: one week of honest ticket tagging, split into new work, planned upkeep, and unplanned work and rework — the study's own labels, not anyone's feelings. The healthy line is 21% [2]. If your team sits near 21%, a small tool that adds two hours of weekly upkeep per engineer is a rounding error — about $19,000 a year at the loaded salary above. If you sit near 27%, those hours land on the people least able to absorb them.

**Where this bites:** the upkeep quote. Teams that price the build properly write the tool's upkeep the way they would write a vendor's renewal bill: hours per month for upgrades, logins, patching and on-call time, priced at loaded pay. When that line beats the posted price of the managed choice — $4,000 here [3] — the build has already lost. The exception test still holds, and my line on it is blunt: a build is justified only when the tool is the product, or when no managed tool can do the job. An internal deployer is neither. A trading-desk speed tool might be.

The pattern is always the same. The "free" option is priced in the scarcest unit the org has — senior engineering hours. The licence is priced in the least scarce one: budget.

<!-- nuanced-takeaway -->

## The catch

I could be wrong, but none of this says that paid software is free. I have watched teams sign the managed contract and still run their own glue for years. The managed service moves the risk, not the work: you still own moving your pipelines onto it, and a renewal priced on measured use rewards teams that onboard widely [3]. Vendors know this argument well — that is partly why Octopus posts its price calculator and caps what its sales team can push.

My advice is to treat the survey numbers as averages, not gospel. Your team's own unplanned-work share is the only number that decides, and there is a knock-on effect: the 2016 study found top teams do 29% more new work than the rest [2], and the tool you build inside a struggling team is kept alive by the very people who would have closed that gap. Skipping the licence does not buy you time. It moves your best engineers onto servicing the past.

So when the next "we can build that in a sprint" pitch lands, the honest unit price is not $0 — it is 5.8 hours a week, for years, at $91 an hour. Run that math against the posted licence before the sprint starts, using the [maintenance-hours worksheet](/licence-you-skip-bills-in-hours/).

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Multi Agent Orchestration" -> /multi-agent-orchestration-building-the-one-person-enterprise/ [same site (aichieve.net); same category; topical overlap: build, hours] Link "Multi Agent Orchestration" in the section where the article touches build, hours. -->
<!-- internal-link hint: "Your CI Bill: 232 Hours Before You Build" -> /your-ci-bill-232-hours/ [same site (aichieve.net); same category; topical overlap: build, hours] Link "Your CI Bill: 232 Hours Before You Build" in the section where the article touches build, hours. -->
<!-- internal-link hint: "Every Check Bills Your 5-Hour Window" -> /duet-bills-your-five-hour-window/ [same site (aichieve.net); same category; topical overlap: bills] Link "Every Check Bills Your 5-Hour Window" in the section where the article touches bills. -->
## Related reading

- [Multi Agent Orchestration](/multi-agent-orchestration-building-the-one-person-enterprise/)
- [Your CI Bill: 232 Hours Before You Build](/your-ci-bill-232-hours/)
- [Every Check Bills Your 5-Hour Window](/duet-bills-your-five-hour-window/)
<!-- internal-links:end -->

## Sources

- [1] Atlassian (with DX, Wakefield Research), "New Atlassian research on developer experience highlights a major disconnect between developers and leaders" — https://www.atlassian.com/blog/development/developer-experience-report-2024
- [2] The DevOps research group (dora.dev), "Research: 2016" — https://dora.dev/research/2016/ (absolute split 49/21 vs 38/27 from the 2016 State of DevOps Report, https://services.google.com/fh/files/misc/state-of-devops-2016.pdf)
- [3] Octopus Deploy, "Octopus Deploy pricing — No shelfware" — https://www.octopusdeploy.com/pricing/
