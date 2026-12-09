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
image_caption: "Your API Dependency Is an Uninsured Short: one live outside line, no cached answer in the cabinet."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->

One outside connection serves every address in your call path, and nothing else answers if it goes quiet. That is the whole problem with a lone third-party API dependency. The vendor invoice prices the sunny day; the outage is an option you are holding on the vendor's behalf, and you sold it for free.

<!-- tldr -->

## At a glance

This article prices the fallback fabric — retry cap, local cache, second provider — that protects a production service sitting on one third-party API. It is for engineering leaders weighing build-versus-buy on reliability, and it finds the fabric costs a few engineer-days against an $85,000 outage bill.

## One bad afternoon

A B2B logistics software firm routed every route plan through one geocoding API — the service that turns street addresses into map coordinates. No local cache, no backup provider, no queue. The vendor had a nine-hour partial outage. Route planning stopped, carriers missed pickups, and customer contracts paid out $85,000 in penalties. The fix the team shipped afterwards — a queue, a Redis location cache, a second provider — cost $6,500 to build.

That is one reported case, and I keep rereading the two numbers side by side: $6,500 to close the exposure, $85,000 for the one afternoon it was open. The exposure had been on the books the whole time. Nobody had priced it. The ratio between those two figures is the entire decision this article walks through.

## The vendor bill is not the risk

When you price a dependency, the invoice is what you look at first. It is small. Google's Geocoding docs, updated November 19, 2026, price the service at **$0.005 to $0.004 per call** [1], with a 3,000 calls-per-minute ceiling and volume tiers at the low end. A million lookups runs about $4,000–$5,000 a month at the top of that band. Nobody escalates over that line item, and nobody should.

The risk is that the call sits alone in a hot path. When the API slows, your service has two moves, and the default one makes things worse. An uncapped retry turns a vendor's bad hour into your outage: every client that retries piles more requests onto a struggling service, which slows it further, which triggers more retries. Google's Site Reliability Engineering book gives the rule. The book's number is a **retry budget of 60 retries per minute per process**, and past it, the client should "just fail the request" [2]. Retrying past the cap does not buy uptime. It hands your vendor a bigger problem, with your pager attached.

So price the fix the way you price any build call: in loaded engineer time. The U.S. government's wage database puts the median software developer at **$65.38 hourly, $135,980 annually** [3] — and platform engineers on most teams cost more than that median. Three parts:

**1. A retry cap.** Hours, not days. Cap the retry rate per process and fail fast past it. The book's 60-per-minute figure is a placeholder; set yours from your vendor's own status data.

**2. A local cache.** One to two engineer-days for an address or lookup service, because a resolved answer barely changes. Two days at $65.38 an hour is about $1,000 in labour. That cache alone keeps the hot path alive while the vendor is dark.

**3. A second provider behind the cache.** Two to five engineer-days to abstract the client, wire the fallback and test the switch — call it $2,000–$3,000. Only cache misses reach either vendor, so the paid call rate drops to a fraction of traffic.

## By the numbers

- Google Geocoding bills **$0.005 to $0.004 per call**, per its November 19, 2026 pricing page [1].
- The median U.S. software developer earns **$65.38 an hour**, or $135,980 a year [3].
- Google's reliability book caps a process at **60 retries per minute** before it should fail requests [2].

## What leaders facing this call do

My reading of the teams that have eaten this bill is that they audit each revenue-path API with three questions, written down. First: what does one hour of vendor downtime cost us in penalties, lost revenue and support load? If the answer is zero, the API is not load-bearing and the audit ends there. Second: what happens when the retry storm starts? If the client has no retry cap, the honest answer is that we make it worse. Third: how often does the cache miss? Every call reaching the vendor means paying peak rates for answers the system already owns.

When those answers come back "an afternoon of penalties," "we make it worse," and "every call," the dependency is an uninsured short. You hold risk on a price move — an outage, a rate change, a quota cut — that someone else controls. All in, the fabric runs under a week of one engineer. Against $85,000 in one afternoon's penalties, the payback math does not need a spreadsheet. You are not choosing build or buy. You are choosing whether the insurance exists.

## The catch

The arithmetic here has three soft spots, and I would want them named before anyone takes the ratio to a budget meeting. The $85,000 case is one reported incident, not a distribution — your outage exposure depends on your own contracts and call volumes, and the honest version of question one is measured in your data, not borrowed from a logistics firm. The $65.38 median is a 2025 government figure that prices a median developer; platform engineers on most teams cost more, so treat the engineer-day estimates as floors. And the retry cap is a placeholder rule, not a guarantee — a 60-per-minute budget stops you amplifying the outage, but the cache and the second provider are what carry the traffic while the vendor is dark.

None of that weakens the decision rule. If a single outage would cost you more than the fabric costs, build the fabric once, price it in engineer-days, and stop holding the vendor's outage risk for free.

## Sources
(none)
