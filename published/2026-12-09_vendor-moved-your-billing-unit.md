---
kind: news
title: "25 Apps, One Bill: AWS Rewrites Your Hosting"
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
meta_title: "25 Apps, One Bill: AWS Rewrites Your Hosting"
meta_title_source: "derived_from_title"
meta_description: "On Nov 30, Amazon relaunched Amplify at re:Invent with a pitch aimed at the oldest fear in cloud work: the surprise bill."
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/vendor-moved-your-billing-unit/featured.jpg"
image_style: "paper_collage"
image_model: "nanobanana"
image_alt: "Amazon Flattens Bills, Cloudflare Moves Meters. Torn paper invoice slips scattered thick on the left, one pristine bill sheet lying flat on"
image_caption: "Amazon Flattens Bills, Cloudflare Moves Meters: A steady cloud bill is now a product you buy, and the unit you're billed by can change."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
On Nov 30, Amazon relaunched Amplify at re:Invent with a pitch aimed at the oldest fear in cloud work: the surprise bill. Hosting, a Postgres database, sign-in, and a generated data interface now arrive as one service. Code reaches a live web address in under a minute. "One monthly plan covers your hosting, database, and sign-in, with no per-seat fees," says the announcement [1]. A free tier carries up to 25 apps and 2 backends. Amazon also began shipping project spend limits, "starting at $20 per month, so you can stay in control of what you spend" [2]. A steady bill, in other words, is now a feature you can buy.

<!-- tldr -->
## At a glance

Two days after Amazon's relaunch, Cloudflare switched every Workers log customer to a new meter without a renewal. This piece reads both moves as one market event, and argues the billing unit — not the price — is what a build-vs-buy sheet must price.

<!-- tension -->
## The unit moved

Hold the two dates together, because the sequence is the story. On Nov 30, Amazon shipped a plan sold as protection against bill shock. On Dec 1, Cloudflare moved every existing Workers Observability customer on a Free, Pro, or Business plan onto a different meter — automatically, no opt-in, no renewal date to hide behind [3]. Enterprise accounts move at their next contract renewal, and nothing before Dec 1 was charged [3].

A price change is an invoice event. A unit change is a migration. Log and trace data left event billing for one shared pool: 50 gigabytes of intake and 10 gigabyte-months of kept data per cycle, then $0.25 per gigabyte in and $0.10 per gigabyte-month stored [3]. The old meter counted events — 20 million included a month, then $0.60 per extra million. Cloudflare's stated reason for dropping it: logs "vary dramatically in size" [3].

The docs hand you the numbers that prove what the switch does. An average Workers log event weighs 4.84 kilobytes at full size, fields the service adds included [5]. Data is kept for seven days. So storage charges start at about 43 gigs taken in — before the 50-gig intake quota even runs out [3]. You hit the storage bill first. I read that table twice before accepting it: the quota you would watch is not the quota that bills you first.

Cloudflare's own worked example makes the math plain. A paid team taking in 75 gigs per cycle owes $6.25 in intake overage and $0.75 in kept-data overage. $7.00 total [3]. Small numbers, until an agent fleet logs verbosely and its output triples in a week. Mirror the same logs into Log Explorer and you meet a second meter: $1 per gig, kept 30 days [3].

## By the numbers

- 4.84 kilobytes: the mean size of a Workers log event, counted at full size, fields the service adds included [5].
- 43 gigs: the intake level where kept-data charges begin on a paid plan, ahead of the 50-gig intake quota itself [3].
- $7.00: the total overage in Cloudflare's worked example for a paid team taking in 75 gigs per cycle [3].

<!-- tactical-insight -->
## Selling the antidote

The two launches are not opposites; they are one market reacting to itself. Amazon priced bill shock as a product problem: one plan, no seats, spend limits enforced by the platform itself. The relaunched service is built for coding agents on purpose — an agent deploys with one command or a Git push, Amplify recognizes more than 15 frameworks, the interfaces describe themselves, and a skill pack teaches agents the tested paths so they retry less [2]. Agents create usage faster than people do. Less predictably, too. The cap is the product. My reading, held loosely: Amazon is not selling hosting, it is selling the absence of fear.

Cloudflare re-metered under a fleet that is growing for the same reason — its AI gateway logs share the new pool with Workers logs [3]. Usage-based billing for AI workloads is not an accident. It is the industry's answer to loads nobody can forecast.

One caution on the Amazon side: do not take a price point from a headline. Amazon's own pricing page for the service still lists the old pay-as-you-go card — $0.01 per build minute on a standard machine, $0.15 per gig served, $15 a month for a firewall add-on per app [6]. The one-plan framing is verified in the launch post; exact plan prices come from third-party write-ups, not from Amazon's page. Check before you budget.

What belongs in a build-vs-buy sheet now, if it holds one price cell per vendor: count your own usage in the vendor's unit — gigs, not events, because event counts will lie about a bill priced in gigabytes [5]; the same discipline the desk argued for AI coding seats in [measure-or-renew](/ai-coding-seats-measure-or-renew/). Set the cap where the meter is, since a budget line on a slide stops nothing. And price the exit while you still like the vendor, because the unit is the contract. Cloudflare ships its own export paths to data stores you own, plus open telemetry export to any provider [4]. For a database bundled into a platform plan, the exit is a migration — write that estimate into the buy column before you sign.

<!-- nuanced-takeaway -->
## The catch

The build-versus-buy call used to hinge on seats, lock-in, and a maintenance tax you could spread over years. Those still matter. But the newest risk term is narrower and meaner: the price cell in the buy column now has a calendar. Amazon's answer is to sell you a cap. Cloudflare's answer this month was to change the unit and tell you in the docs. Both moves are rational. Neither is yours to forgive. What I am watching next: does the Amplify pricing page get a plan card before the first renewals? Until then, treat every platform bill like a production dependency — the same discipline as [measuring AI coding seats before renewal](/ai-coding-seats-measure-or-renew/): measured in the vendor's own unit, capped at the meter, exit-priced early. The teams that did that were not surprised on Dec 1. The teams that did not found out from the invoice.

*Figures above as of Dec 9, 2026, from Amazon and Cloudflare's own pages.*

## Related reading

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Cloud Uptime SLAs Are Not Insurance" -> /sla-credit-is-not-insurance/ [same site (aichieve.net); same category; topical overlap: amazon, bill, cloud] Link "Cloud Uptime SLAs Are Not Insurance" in the section where the article touches amazon, bill, cloud. -->
<!-- internal-link hint: "Cloud Support Costs" -> /your-support-bill-an-engineer-at-190k/ [same site (aichieve.net); same category; topical overlap: bill, cloud] Link "Cloud Support Costs" in the section where the article touches bill, cloud. -->
<!-- internal-link hint: "OpenAI just made the agent loop a commodity" -> /openai-just-made-the-agent-loop-a-commodity/ [same site (aichieve.net); same category; topical overlap: moved, work] Link "OpenAI just made the agent loop a commodity" in the section where the article touches moved, work. -->
## Related reading

- [Cloud Uptime SLAs Are Not Insurance](/sla-credit-is-not-insurance/)
- [Cloud Support Costs](/your-support-bill-an-engineer-at-190k/)
- [OpenAI just made the agent loop a commodity](/openai-just-made-the-agent-loop-a-commodity/)
<!-- internal-links:end -->

## Sources

- [1] Amazon Web Services, "Reintroducing AWS Amplify for web apps that go live in under a minute", in AWS What's New, 2026-11-30 — https://aws.amazon.com/about-aws/whats-new/2026/11/reintroducing-aws-amplify-for-web-apps
- [2] Amazon Web Services News Blog, "AWS builds new paths from idea to app for developers", 2026-11-30 — https://aws.amazon.com/blogs/aws/aws-builds-new-paths-from-idea-to-app-for-developers
- [3] Cloudflare, "Pricing · Cloudflare Observability docs", effective 2026-12-01 — https://developers.cloudflare.com/observability/pricing
- [4] Cloudflare, "Traces · Cloudflare Workers docs" — https://developers.cloudflare.com/workers/observability/traces
- [5] Cloudflare, "Datasets · Cloudflare Observability docs" — https://developers.cloudflare.com/observability/logs/datasets
- [6] Amazon Web Services, "AWS Amplify pricing" (legacy pay-as-you-go rate card, fetched 2026-12-09) — https://aws.amazon.com/amplify/pricing/
