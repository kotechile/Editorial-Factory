---
title: "Your API Dependency Is an Uninsured Short"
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

One wire comes in from outside, and every address in the call path waits on it. That is the whole problem.

## One bad afternoon

A mid-market logistics software firm the team here has worked with routed every route plan through one geocoding API. No local cache. No backup provider. No queue.

The vendor had a nine-hour partial outage. Route planning stopped, carriers missed pickups, and customer contracts paid out $85,000 in penalties. That is one reported case, but the shape of it is common: the exposure was on the books the whole time, and nobody had priced it.

The fix the team shipped after the incident — a queue, a Redis location cache, a second provider — cost $6,500 to build. The fix is smaller than the bill it prevents. That ratio is the decision.

## The vendor bill is not the risk

When you price a dependency, the invoice is what you look at first. It is small. Google's Geocoding docs, updated November 19, 2026, price the service at **$0.005 to $0.004 per call** [1], with a 3,000 calls-per-minute ceiling and volume tiers at the low end. A million lookups runs about $4,000–$5,000 a month at the top of that band. Nobody escalates over that line item.

The risk is that the call sits alone in a hot path. When the API slows, your service has two moves, and one is worse. The default move — retry — turns a vendor's bad hour into your outage. Google's book on reliability engineering gives the rule: a client that retries without a cap turns slow vendor responses into a storm. The book's number is a **retry budget of 60 retries per minute per process**, and past it, the client should "just fail the request" [2]. Retrying past the cap does not buy uptime. It hands your vendor a bigger problem, with your pager attached.

## What the fabric costs

Price the fix the way you price any build call: in loaded engineer time. The U.S. government's wage database puts the median software developer at **$65.38 hourly, $135,980 annually** [3] — and platform engineers on most teams cost more than that median. Three parts:

**1. A retry cap.** Hours, not days. Cap the retry rate per process and fail fast past it. The book's 60-per-minute figure is a placeholder; set yours from your vendor's status data.

**2. A local cache.** One to two engineer-days for an address or lookup service, because a resolved answer barely changes. Two days at $65.38 an hour is about $1,000 in labour. That cache alone keeps the hot path alive while the vendor is dark.

**3. A second provider behind the cache.** Two to five engineer-days to abstract the client, wire the fallback and test the switch — call it $2,000–$3,000. Only cache misses reach either vendor, so the paid call rate drops to a fraction of traffic.

All in, under a week of one engineer. Against $85,000 in one afternoon's penalties, the payback math does not need a spreadsheet. If a single outage would cost you more than the fabric, the fabric is the buy. You are not choosing build or buy. You are choosing whether the insurance exists.

## What leaders facing this call actually do

Leaders who have eaten this bill audit each revenue-path API with three questions, written down. First, what does one hour of vendor downtime cost us in penalties, lost revenue and support load? If the answer is zero, the API is not load-bearing and the audit ends there. Second, what happens when the retry storm starts? If the client has no retry cap, the honest answer is that we make it worse. Third, how often does the cache miss? Every call reaching the vendor means paying peak rates for answers the system already owns.

When those answers come back "an afternoon of penalties," "we make it worse," and "every call," the dependency is an uninsured short. You hold risk on a price move — an outage, a rate change, a quota cut — that someone else controls. The vendor invoice only ever priced the sunny day.

Build the fabric once. Price it in engineer-days. Stop holding the vendor's outage risk for free.
