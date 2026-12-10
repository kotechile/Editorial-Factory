---
title: AI Model Pricing Expires December 15
vertical: enterprise_ai_finops
meta_title: AI Model Pricing Expires December 15
meta_description: Gemini 4 Argon's rate card ends December 15 and calls reroute to Carbon pricing, while FOCUS 1.5 ships a standard that prices models by version. Here is what it changes for your bill.
primary_keyword: AI model pricing
secondary_keywords: [FOCUS 1.5, Gemini 4 Argon deprecation, model rate card]
kind: news
archetype: news
persona: enterprise_cai
one_big_thing: "Google ends Gemini 4 Argon's rate card on December 15 and reroutes calls to Carbon pricing, while FOCUS 1.5 ships a standard that can price models by version. Your model bill is a contract with an expiry date."
date: 2026-12-10
slug: cheap-frontier-model-price-expires-december-15
image:
image_alt:
image_caption:
synthesis: true
sources:
  - https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md
  - https://focus.finops.org/focus-1-5-release-scope
---

<!-- lead -->
Your cheap frontier model price expires December 15, and the bill that replaces it is already written. Google's Gemini 4 Argon card lists input at $4.00 per million tokens today, but the model's own docs retire it on that date and send every call to Gemini 4 Carbon at Carbon's rates [1]. The same week, the FinOps Foundation ratified FOCUS 1.5 — its open format for cloud billing data, a shared shape that makes bills from different vendors comparable — whose new SKU Price dataset records list prices, negotiated prices, the dates each applies, and volume tiers [2]. A stock-keeping unit (SKU) here means one priced product line, so the dataset can price a model by version, not just by name. If you run live traffic on a pinned model version, the impact is immediate: the price you budgeted is a contract with an expiry date, and those dates are now landing on production workloads.

<!-- tldr -->
## At a glance
This piece is for enterprise cost and platform teams running frontier models in production. Google retires Gemini 4 Argon on December 15 and reroutes calls to Carbon at Carbon's rates, just as FOCUS 1.5 ships a version-aware price standard. The finding: model pricing now changes by version.
<!-- tension -->
## Why rate cards expire

The timeline runs tight. The FinOps Foundation ratified FOCUS 1.5 on December 3, 2026 and announced it publicly on December 10 [2]. Five days later, Argon hits its retirement date, and the model doc states plainly that calls reroute to Gemini 4 Carbon at Carbon's rates [1]. I read those two events as one shift, not a coincidence: pricing is moving from the vendor's marketing page to the version row of a spec.

The mechanism is version-pinned pricing. Argon's card today shows $4.00 input and $20.00 output per million tokens, plus implicit context caching at $0.20 per million tokens [1]. None of that survives the switchover — the traffic keeps flowing, but the meter switches to a different model's rate card without a migration ticket on your side [1]. This hurts teams whose forecasts and unit-cost dashboards are keyed to a model name rather than a model version. It helps teams already exporting bills in the SKU Price shape, because the dataset records the dates each price applies — exactly the field you need to catch an expiry before it lands [2]. The broader context is the [AI stack and tool total cost of ownership](/ai-stack-tool-tco/) conversation: tool costs were always versioned and amortized, and model costs are now catching up to that discipline.

## By the numbers
- **$4.00 per million input tokens:** the Argon card today, which stops applying to your traffic at the switchover [1].
- **$20.00 per million output tokens:** Argon's output rate, priced on the same expiring card [1].
- **$0.20 per million tokens:** implicit context caching on Argon, billed on that card too [1].

<!-- tactical-insight -->
## What I'd watch

The teams closest to this are doing three things, from what the sources show. Cost leads are freezing a price-version registry — a record of which rate card each production workload is billed against — because the Argon doc shows a card can vanish while the endpoint keeps answering [1]. FinOps teams are testing the SKU Price dataset against their bills now, but with eyes open: the Foundation publishes it as a preview that may change in the next version without notice [2]. Platform teams are re-estimating migration bills on the replacement model's own rate card rather than the retired one; an OpenAI-side migration date circulating in briefings could not be checked against a retrievable deprecation table, so I'd treat any specific shutdown date there as unconfirmed until the primary doc is refetched.

The signal that answers the open question next is Carbon's published card. If Google posts Carbon's rates before the switchover, the gap between Argon's prices and Carbon's becomes the first measurable cost of a version expiry [1]. I'd also watch whether the dataset graduates from preview to ratified, since that decides whether version-aware price history is a durable standard or a moving target [2].

<!-- nuanced-takeaway -->
## The catch

The honest limitation is that the standard arriving to solve this is itself unfinished. FOCUS 1.5 is the current published version and its SKU Price dataset is verified as shipped, but the Foundation labels the dataset a preview that can change without notice [2]. A team that builds its price-version registry on it today is trading an expiring vendor contract for an unstable spec. There is a second wrinkle from the Anthropic side of the market: its newer tokenizer — the tool that splits text into billable pieces — produces about 30% more tokens for the same text, with the exact increase depending on content and workload [3]. That means even a frozen rate card does not freeze the bill, because the token count shifts with the tokenizer. I find that the harder lesson: the expiry date on the price is visible in the docs, but the expiry date on your token counts never announces itself.

## Sources
- [1] Google, "Gemini 4 Argon model documentation," 2026-12-10 — https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md
- [2] FinOps Foundation, "FOCUS 1.5 release scope," 2026-12-10 — https://focus.finops.org/focus-1-5-release-scope
- [3] Anthropic, "Pricing," 2026-12-10 — https://docs.anthropic.com/en/docs/about-claude/pricing.md
