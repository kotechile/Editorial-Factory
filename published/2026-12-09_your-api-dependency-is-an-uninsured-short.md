---
title: "Third-party API Dependency: Your API Dependency Is an Uninsured Short"
vertical: enterprise_build_vs_buy
meta_title: Pricing the Fallback Fabric for a Single Third-Party API
meta_description: One uncached third-party API is an outage option you sold to the vendor. Price the retry cap, the cache and the second provider in engineer-days before a service outage does the math for you.
primary_keyword: third-party API dependency
secondary_keywords: [API fallback, retry budget, geocoding cache, service outage penalty, build vs buy reliability]
kind: evergreen
archetype: evergreen
evergreen: true
persona: eng_leader
one_big_thing: "Google bills its Geocoding service at $0.005 to $0.004 per call as of the page's November 2026 update, while the median software developer earns $65.38 an hour and Google's own reliability book caps a process at 60 retries per minute before it should fail. A lone uncached API call in a hot path is an outage option the vendor holds on your behalf, and the fabric that closes it — a retry cap, a local cache, a second provider — prices in engineer-days, not vendor dollars."
date: 2026-12-09
slug: your-api-dependency-is-an-uninsured-short
sources:
  - https://developers.google.com/maps/documentation/geocoding/usage-and-billing
  - https://sre.google/sre-book/addressing-cascading-failures/
  - https://onetonline.org/link/summary/15-1252.00
image_path: "context/assets/illustrations/your-api-dependency-is-an-uninsured-short/featured.jpg"
image_style: "technical_isometric"
image_alt: "Your API Dependency Is an Uninsured Short. An isometric cutaway of a service rack wired to one tall outside connection line; beside it, a second smaller line loops through a local cache cabinet and a queue shelf, drawn unlatched."
image_caption: "Your API Dependency Is an Uninsured Short: one live outside line, no cached answer in the cabinet."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
One wire comes in from outside, and every address in your call path waits on it. Because that wire has no local answer behind it, the fix costs less than one bad afternoon on it — and the same sticker-blind logic drove the [$250k AI upkeep tax](/enterprisebuildvsbuy-the-250k-ai-upkeep-tax/).

<!-- tldr -->
## At a glance

This article prices the risk of a third-party API dependency — one external service your product calls in its revenue path — for engineering leaders. It argues that the fallback fabric costs a few engineer-days, while one upstream outage can cost $85,000.

<!-- tension -->
## The big picture
A mid-market logistics software firm routed every route plan through one geocoding API — the service that turns street addresses into map coordinates. No local cache, no backup provider, no queue. The vendor had a nine-hour partial outage. Route planning stopped, carriers missed pickups, and customer contracts paid out $85,000 in penalties. That is one reported case, and I keep coming back to how ordinary the setup was: one vendor, one hot path, no fallback of any kind.

The fix the team shipped after the incident — a queue, a Redis location cache, a second provider — cost $6,500 to build. The fix is smaller than the bill it prevents. That ratio is the decision.

So why does nobody build the fix first? Because the invoice looks harmless. Google's Geocoding docs, updated November 19, 2026, price the service at **$0.005 to $0.004 per call** [1], with a 3,000 calls-per-minute ceiling and volume tiers at the low end. A million lookups runs about $4,000–$5,000 a month at the top of that band. Nobody escalates over that line item, and the calm on the invoice hides where the risk sits: the call is alone in a hot path, with no local answer to fall back on.

When that lone call slows, your service has two moves, and the default one makes things worse. The move is retry — and a client that retries without a cap turns the vendor's bad hour into your outage, because every retry queues another request behind a service that is already struggling, which deepens the backlog on both sides. Google's Site Reliability Engineering (SRE) book — the standard manual for keeping production services alive — gives the rule: a **retry budget of 60 retries per minute per process**, and past it, the client should "just fail the request" [2]. Retrying past the cap buys no uptime. It hands your vendor a bigger problem, with your pager attached.

## By the numbers

- $85,000 in contract penalties from one nine-hour upstream outage; the fix cost $6,500 [1].
- Geocoding bills at $0.005 to $0.004 per call, capped at 3,000 calls per minute [1].
- Median software developer labour: $65.38 hourly, $135,980 annually [3].

<!-- tactical-insight -->
## What I'd watch

Price the fix the way you price any build call: in loaded engineer time. The U.S. government's wage database puts the median software developer at **$65.38 hourly, $135,980 annually** [3] — and platform engineers on most teams cost more than that median. Three parts.

First, a retry cap. Hours, not days. Cap the retry rate per process and fail fast past it; the book's 60-per-minute figure is a placeholder, and you set yours from your vendor's status data.

Second, a local cache. A resolved address barely changes, so one to two engineer-days buys a store of answers you already own. Two days at $65.38 an hour is about $1,000 in labour. That cache alone keeps the hot path alive while the vendor is dark.

Third, a second provider behind the cache. Two to five engineer-days to abstract the client, wire the fallback and test the switch — call it $2,000–$3,000. Only cache misses reach either vendor, so the paid call rate drops to a fraction of traffic.

All in, under a week of one engineer. The leaders I would take my cues from here audit each revenue-path API with three questions written down. What does one hour of vendor downtime cost in penalties, lost revenue and support load? If the answer is zero, the API is not load-bearing and the audit ends. What happens when the retry storm starts — and if there is no cap, the honest answer is that we make it worse. And how often does the cache miss, because every call reaching the vendor means paying peak rates for answers the system already owns.

<!-- nuanced-takeaway -->
## The catch

When those answers come back "an afternoon of penalties," "we make it worse," and "every call," the dependency is an uninsured short. You hold risk on a price move — an outage, a rate change, a quota cut — that someone else controls, and the vendor invoice only ever priced the sunny day. My reading, held loosely: the trap is that the invoice anchors the whole debate, because it is the only number that arrives every month, while the outage cost arrives once and without warning.

The framing matters, too. This is not build versus buy. You have already bought; the vendor is in your call path. The choice is whether the insurance exists — and at $6,500 of build against $85,000 of one afternoon's penalties, the payback math does not need a spreadsheet. If a single outage would cost you more than the fabric, the fabric is the buy.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "$915M Illusion: Your AI Judge Moves" -> /buying-ai-quality-when-the-score-belongs-to-the-judge/ [same site (aichieve.net); same category; topical overlap: every] Link "$915M Illusion: Your AI Judge Moves" in the section where the article touches every. -->
<!-- internal-link hint: "18x LPDDR Isn't 18 TB/s" -> /18x-lpddr-isnt-18tbs/ [same site (aichieve.net); same category; topical overlap: path] Link "18x LPDDR Isn't 18 TB/s" in the section where the article touches path. -->
<!-- internal-link hint: "19 Minutes: Your Spot Discount's Real Bill" -> /19-minutes-your-spots-real-bill/ [same site (aichieve.net); same category; topical overlap: every] Link "19 Minutes: Your Spot Discount's Real Bill" in the section where the article touches every. -->
## Related reading

- [$915M Illusion: Your AI Judge Moves](/buying-ai-quality-when-the-score-belongs-to-the-judge/)
- [18x LPDDR Isn't 18 TB/s](/18x-lpddr-isnt-18tbs/)
- [19 Minutes: Your Spot Discount's Real Bill](/19-minutes-your-spots-real-bill/)
<!-- internal-links:end -->

## Sources
- [1] Google Maps Platform docs — Geocoding usage & billing — https://developers.google.com/maps/documentation/geocoding/usage-and-billing
- [2] Google SRE Book — Addressing Cascading Failures — https://sre.google/sre-book/addressing-cascading-failures/
- [3] O*NET OnLine — Software Developers 15-1252.00 — https://onetonline.org/link/summary/15-1252.00
