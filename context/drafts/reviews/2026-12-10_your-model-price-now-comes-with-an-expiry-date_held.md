---
title: "AI Model Pricing: Your Model Price Now Comes With an Expiry Date"
vertical: enterprise_ai_finops
meta_title: Your Model Price Now Comes With an Expiry Date
meta_description: Gemini 4 Argon doubled on December 1, OpenAI retires six models on December 11, and FOCUS 1.5 ships a standard that prices by date. Model cost risk has moved from a rate to a calendar.
primary_keyword: AI model pricing
secondary_keywords: [FOCUS 1.5, Gemini 4 Argon price increase, OpenAI deprecations]
kind: news
archetype: news
persona: enterprise_cai
one_big_thing: "Gemini 4 Argon doubled on December 1, OpenAI retires six models on December 11, and the FinOps Foundation's FOCUS 1.5 shipped a standard that records prices by the dates they apply. Your model bill is a contract with an expiry date."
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
The cheap frontier-model rate was never a price. It was a contract, and this month the contracts started expiring on live traffic. Google's documentation carries the old Gemini 4 Argon card next to the new one: input at $2.00 per million tokens through November 30, then $4.00 starting December 1 [1]. Two days later, on December 3, the FinOps Foundation ratified FOCUS 1.5 — the FinOps Open Cost and Usage Specification, a shared format for billing data — which for the first time lets a bill record prices together with the dates they apply [3]. If you run frontier models in production, read the two events as one thing: the number you budgeted now carries a death date, and the accounting layer that can track it arrived the same month.

<!-- tldr -->
## At a glance
For enterprise cost and platform teams running frontier models in production: Google doubled Gemini 4 Argon rates on December 1, OpenAI retires six models on December 11, and FOCUS 1.5 now prices models by date, not just by name. Your bill is a function of which date you ran on.

<!-- tension -->
## Why rate cards expire

Google wrote the increase into the rate card itself. The card carries both rows: $2.00 per million input tokens through November 30, then $4.00 from December 1 [1]. Output doubles from $10.00 to $20.00 the same day. Cached input — text the model has already read once and kept — goes from $0.10 to $0.20. Batch and Flex inference, the slower and cheaper lanes, double too, from $1.00 to $2.00 in and $5.00 to $10.00 out. Even Priority, the expensive lane, doubles from $3.60 to $7.20 and from $18.00 to $36.00 [1]. Nothing was renegotiated. Nothing broke. The card changed, and the date it changed was published in advance.

OpenAI chose a blunter instrument. On December 11 its deprecation table retires six models in one stroke — gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro — and names three replacements: gpt-6.1-sol, gpt-6.1-terra and gpt-6-luna [2]. The deadline is fixed and long-noticed, dated June 11 [2]. What the table does not carry is the bill. The retirement is documented; the cost of the replacement model is something you have to go find on a separate pricing page. I read the deprecation entry twice looking for a rate, and there is none — that absence is the story.

The accounting side caught up the same week. The FinOps Foundation ratified FOCUS 1.5 on December 3 and announced it publicly today, December 10 [3]. Its new SKU Price dataset — a stock-keeping unit is one priced product line — carries a provider's prices on their own, separate from consumption: list and negotiated prices, the dates each price applies, quantity tiers, and the accounts eligible for them [3]. Today a billing record shows only the rate a charge was billed at. With the dataset, you can test that rate against the list price, the next tier, or your contracted rate, and you can price a planned workload before it runs.

No single document says what the three say together. Google's card prices nothing but Google. OpenAI's table names replacements but carries no rates. FOCUS meters and prices nothing at all. The reader's problem lives in the gap between them: a 2027 forecast built off any current price list is already wrong, because the lists carry their own expiry dates — and the unit of measure can drift without a price moving. That last part has a name. Anthropic's documentation states plainly that its newer tokenizer — the rule that splits text into billable pieces — produces roughly 30% more tokens for the same text, with the exact increase depending on content and workload [4]. A frozen rate card does not freeze the bill when the tokenizer changes, because the same sentence becomes more tokens.

## By the numbers
- Every tier on the Gemini 4 Argon card doubled overnight, November 30 to December 1 [1].
- Six models leave OpenAI's API on December 11, with replacements named and notice dated June 11 [2].
- Anthropic's newer tokenizer produces roughly 30% more tokens for the same text [4].

<!-- tactical-insight -->
## What I'd watch

Three moves follow from the sources. First, freeze a price-version registry: a record of which rate card, and which dates, each production workload is billed against. FOCUS 1.5's dataset is built for this — each price record carries its effective dates, and history comes from keeping successive snapshots where a provider does not publish past prices [3]. Second, re-estimate every forecast on the doubled rates, not the introductory ones. The cheapest way to misbudget is to treat an introductory rate as a structural one. Third, log the replacement model's own rate card before the December 11 migration — the deprecation table tells you what to switch to, and it will not tell you what the switch costs.

The signal I am watching next is whether other vendors start publishing dated changes as openly as Google does. Both rates visible, with dates, on one card, beats a silent deprecation email — and honesty here has a use. A visible expiry is a budgetable expense. A silent one is a variance.

<!-- nuanced-takeaway -->
## The catch

The standard arriving to solve this is itself unfinished. The SKU Price dataset ships in FOCUS 1.5 as a preview, and the Foundation says its columns may change in the next version based on implementer feedback [3]. A team that builds its price-version registry on it today is trading an expiring vendor contract for an unstable spec — better, but not settled. The deeper limit is on the unit of measure: FOCUS records prices and dates, but the tokenizer that decides how many tokens your text becomes is not in the spec, and Anthropic's own docs put that drift near 30% [4]. The expiry date on a price is printed in the documentation. The expiry date on your token count never announces itself. My reading: price by version, and still run a token recount on every model migration — the calendar catches the rate, but only a recount catches the unit.

## Sources
- [1] Google, "Gemini 4 Argon model documentation," read 2026-12-10 — https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md
- [2] OpenAI, "Deprecations," read 2026-12-10 — https://platform.openai.com/docs/deprecations
- [3] FinOps Foundation, "FOCUS 1.5 release scope," read 2026-12-10 — https://focus.finops.org/focus-1-5-release-scope
- [4] Anthropic, "Pricing," read 2026-12-10 — https://docs.anthropic.com/en/docs/about-claude/pricing.md
