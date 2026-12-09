---
kind: news
title: "The Vendor Moved Your Billing Unit While You Slept"
slug: vendor-moved-your-billing-unit
vertical: enterprise_build_vs_buy
date: 2026-12-09
persona: eng_leader
synthesis: true
sources:
  - https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps
  - https://aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers
  - https://developers.cloudflare.com/observability/pricing
  - https://developers.cloudflare.com/workers/observability/traces
  - https://developers.cloudflare.com/observability/logs/datasets
  - https://aws.amazon.com/amplify/pricing/
---

<!-- lead -->
On Nov 30, Amazon relaunched Amplify with a pitch aimed at the oldest fear in cloud work: the surprise bill. Hosting, a Postgres database, sign-in, and a generated data interface now ship as one service. "One monthly plan covers your hosting, database, and sign-in, with no per-seat fees," says the announcement [1]. A free tier carries up to 25 apps and 2 backends. Amazon also began shipping spend limits for projects "starting at $20 per month, so you can stay in control of what you spend" [2]. A steady bill, in other words, is now a feature you can buy.

<!-- tldr -->
## At a glance

Two cloud vendors answered the same fear this month: the bill you cannot predict. Amazon relaunched Amplify on Nov 30 selling a capped monthly plan. On Dec 1, Cloudflare moved Workers logs to a new billing unit. This piece compares the two moves for engineering leaders.

<!-- tension -->
## The unit moved

Two days later, on Dec 1, every Cloudflare account on Free, Pro, or Business that used Workers logs moved to a different meter. Not at renewal — on its own [3]. Log and trace data left event billing and joined one shared pool: 50 gigabytes of intake and 10 gigabyte-months of kept data per cycle, then $0.25 per gigabyte in and $0.10 per gigabyte-month stored [3]. No one on those teams opted in. No one had to.

A price change is an invoice event. A unit change is a migration, and the docs hand you the numbers that prove it. An average Workers log event weighs 4.84 kilobytes at full size, fields the service adds included [5]. Data is kept for seven days. So storage charges start at about 43 gigs taken in — before the 50-gig intake quota even runs out [3]. You hit the storage bill first, and the intake bill second.

Cloudflare's own worked example: a paid team taking in 75 gigs per cycle owes $6.25 in intake overage and $0.75 in kept-data overage. $7.00 total [3]. I read that table twice before noticing what it leaves out — the example assumes a quiet fleet, and agent workloads are not quiet. Mirror the same logs into Log Explorer and you meet a second meter: $1 per gig, kept 30 days [3].

## By the numbers

- 4.84 kilobytes: the mean size of a Workers log event, counted at full size, fields the service adds included [5].
- 43 gigs: the intake level where kept-data charges begin on a paid plan — ahead of the 50-gig intake quota itself [3].
- $7.00: the total overage in Cloudflare's worked example for a paid team taking in 75 gigs per cycle [3].

<!-- tactical-insight -->
## Selling the antidote

The two launches are not opposites; they are one market reacting to itself. Amazon priced bill shock as a product problem: one plan, no seats, spend limits enforced by the platform itself. The new service is built for coding agents on purpose — an agent deploys with one command, Amplify recognizes more than 15 frameworks, the interfaces describe themselves, and a skill pack teaches agents the tested paths so they retry less [2]. Agents create usage faster than people do, and less predictably. The cap is the product. My reading, held loosely: Amazon is not selling hosting, it is selling the absence of fear.

Cloudflare re-metered under a fleet that is growing for the same reason — its AI gateway logs share the same pool as Workers logs [3]. Usage-based billing for AI workloads is not an accident. It is the industry's answer to loads nobody can forecast.

One caution on the Amazon side: do not take a price point from a headline. Amazon's own pricing page for the service still lists the old pay-as-you-go card — $0.01 per build minute on a standard machine, $0.15 per gig served, $15 a month for a firewall add-on per app [6]. The one-plan framing is verified in the launch post; exact plan prices come from third-party write-ups, not from Amazon's page. Verify before you budget.

What the teams closest to this are doing now is the tell. They count their own usage in the vendor's unit — gigs, not events, because the 4.84-kilobyte average is what turns an event count into a bill [5]. They set the cap where the meter is, since a budget line on a slide stops nothing. And they price the exit while they still like the vendor, because the unit is the contract. Cloudflare ships export paths to data stores you own, and open telemetry export to any provider [4]. For a database bundled into a platform plan, the exit is a migration — that estimate belongs in the buy column before anyone signs.

<!-- nuanced-takeaway -->
## The catch

Build-vs-buy used to hinge on seats, lock-in, and a maintenance tax you could spread over years. Those still matter. But the newest risk term is narrower and meaner: the price cell in the buy column now has a calendar. Amazon's answer is to sell you a cap. Cloudflare's answer this month was to change the unit and tell you in the docs. Both are rational vendor moves. Neither is yours to forgive. What I am watching next is whether the December invoices push teams to reprice their exits, or just to turn logging down. The teams that measured in the vendor's own unit were not surprised on Dec 1. The teams that did not found out from the invoice.

*Figures above as of Dec 9, 2026, from Amazon and Cloudflare's own pages.*

## Related reading

<!-- internal-links -->

## Sources

- [1] Amazon Web Services, "Reintroducing AWS Amplify for web apps that go live in under a minute", in AWS What's New, 2026-11-30 — https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps
- [2] Amazon Web Services News Blog, "AWS builds new paths from idea to app for developers", 2026-11-30 — https://aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers
- [3] Cloudflare, "Pricing · Cloudflare Observability docs", effective 2026-12-01 — https://developers.cloudflare.com/observability/pricing
- [4] Cloudflare, "Traces · Cloudflare Workers docs" — https://developers.cloudflare.com/workers/observability/traces
- [5] Cloudflare, "Datasets · Cloudflare Observability docs" — https://developers.cloudflare.com/observability/logs/datasets
- [6] Amazon Web Services, "AWS Amplify pricing" (legacy pay-as-you-go rate card, fetched 2026-12-09) — https://aws.amazon.com/amplify/pricing/
