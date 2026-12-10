---
title: AI Model Pricing Now Comes With an Expiry Date
vertical: enterprise_ai_finops
meta_title: AI Model Pricing Now Comes With an Expiry Date
meta_description: Gemini 4 Argon doubled on Dec. 1, OpenAI retires six models on Dec. 11, and the FinOps open billing spec version 1.5 prices by date. AI model pricing risk has moved from a rate to a calendar.
primary_keyword: AI model pricing
secondary_keywords: [FinOps open billing spec, Gemini 4 Argon price increase, OpenAI deprecations]
kind: news
archetype: news
persona: enterprise_cai
one_big_thing: "Gemini 4 Argon doubled on Dec. 1, OpenAI retires six models on Dec. 11, and the FinOps open billing spec version 1.5 now records prices by the dates they apply. AI model pricing is a contract with an expiry date."
date: 2026-12-10
slug: your-model-price-now-comes-with-an-expiry-date
image:
image_alt:
image_caption:
synthesis: true
sources:
  - https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md
  - https://platform.openai.com/docs/deprecations
  - https://focus.finops.org/focus-1-5-release-scope
  - https://docs.anthropic.com/en/docs/about-claude/pricing.md
---

<!-- lead -->
The cheap frontier model rate was never a price. It was a contract, and this month the contracts started expiring on live traffic. Google's model docs for Gemini 4 Argon list both rate cards. Input ran at $2.00 per million tokens through Nov. 30, then $4.00 starting Dec. 1 [1]. One day before that, the FinOps Foundation ratified version 1.5 of its open billing spec — the FinOps Open Cost and Usage Specification — and for the first time a bill can record prices with the dates they apply [3]. Run frontier models in live service, and the two events read as one thing: the number in the budget now carries a death date, and the accounting layer that can track it arrived the same month.

<!-- tldr -->
## At a glance
For enterprise cost and platform teams running frontier models in live service. The FinOps open billing spec — announced today — prices models by date, not just by name. The bill now depends on which date a call ran on.

<!-- tension -->
## Why rate cards expire

Google wrote the increase into the card itself. The Argon doc lists both rows: $2.00 through Nov. 30, 2026, then $4.00 from Dec. 1. Output went from $10.00 to $20.00 the same day. Cached input went from $0.10 to $0.20. Batch and Flex inference double to $2.00 in and $10.00 out. Even Priority, the costly lane, doubles from $3.60 to $7.20 and from $18.00 to $36.00 [1]. Nothing was renegotiated and nothing broke. The card just changed, on a date published weeks in advance.

OpenAI chose a blunter tool. On Dec. 11 its retirement table takes six models off the API in one stroke — gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro — and names the replacements: gpt-6.1-sol, gpt-6.1-terra and gpt-6-luna [2]. The notice went out June 11, so the deadline is no surprise. What the page does not carry is the bill. Market trackers following the migration report that the smaller legs re-price upward, with gpt-5-mini traffic moving to a replacement whose input rate sits several multiples higher. Hold those deltas loosely until OpenAI's own pricing page lists them — and note what that hunt means: the retirement is documented, the repricing is not.

I read the third event as the quiet one. The FinOps Foundation ratified version 1.5 of its spec on Dec. 3 and announces it publicly today [3]. Its new price catalog dataset carries a provider's prices on their own, apart from usage: list and negotiated prices, the dates each applies, volume tiers, and the accounts eligible for them [3]. A billing record today shows only the rate a charge was billed at. With the catalog, a team can test the rate it pays against the list price, the next tier, or its contracted rate — and can price a planned workload before it runs.

No one of these documents says what the three together say. Google's card prices only Google, and it does not mention migrations. OpenAI's table names replacements but carries no rates. The spec meters and prices nothing at all. The reader's problem lives in the gap: an AI model pricing forecast built off any current rate card is already wrong, because the cards now carry their own expiry dates, and the unit of measure can drift while the price stands still. That drift has a name in the market already. Anthropic's docs state that its newer tokenizer — the rule that splits text into billable pieces — yields roughly 30% more tokens for the same text, with the exact increase depending on content and workload [4]. A frozen rate card does not freeze the bill when the token count moves, because the same sentence becomes more tokens.

## By the numbers
- **2× overnight:** every tier on the Gemini 4 Argon card, standard to priority, doubled from November 30 to December 1 [1].
- **6 models in one day:** the gpt-5 family and o3 leave OpenAI's API on December 11 [2].
- **~30% more tokens for the same text:** Anthropic's newer tokenizer, per its own pricing docs [4].

<!-- tactical-insight -->
## What I'd watch

Three moves follow from the sources. Cost leads can freeze a price-version registry — a record of which rate card, and which dates, each live workload is billed against. The new catalog is built for this: each price record carries its effective dates, and history comes from keeping successive snapshots where a provider does not publish past prices [3]. Forecast owners can re-run their numbers on the doubled rates, not the introductory ones; assuming an introductory rate is structural is the cheapest way to misbudget. Migration owners can log the replacement model's own rate card before Dec. 11 — the retirement page says what to switch to, and it will not say what the switch costs. The same discipline applies to the meter itself, as the [prompt caching layout economics](/prompt-caching-layout-economics/) breakdown showed: layout, not rate, is the other half of the bill. I'd also watch whether other vendors adopt Google's style of publishing both rates with dates on one card. That habit beats a silent retirement email on honesty alone. A visible expiry is a budgetable expense; a silent one is a variance.

<!-- nuanced-takeaway -->
## The catch

The standard arriving to fix this is itself unfinished. The price catalog ships in version 1.5 as a preview, and the Foundation says its columns may change in the next version based on implementer feedback [3]. A team that builds its price registry on it today trades an expiring vendor contract for an unstable spec — better, but not settled. I find the deeper gap on the unit side harder to live with. The spec records prices and dates, but the tokenizer that decides how many tokens a text becomes sits outside it, and Anthropic's own docs put that drift near 30% [4]. The expiry date on a price is printed in the docs. The expiry date on a token count never announces itself. Price by version, and still recount tokens on every model migration — the calendar catches the rate, but only a recount catches the unit.

## Sources
- [1] Google, "Gemini 4 Argon model documentation," read 2026-12-10 — https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md
- [2] OpenAI, "Deprecations," read 2026-12-10 — https://platform.openai.com/docs/deprecations
- [3] FinOps Foundation, "FOCUS 1.5 release scope," read 2026-12-10 — https://focus.finops.org/focus-1-5-release-scope
- [4] Anthropic, "Pricing," read 2026-12-10 — https://docs.anthropic.com/en/docs/about-claude/pricing.md
