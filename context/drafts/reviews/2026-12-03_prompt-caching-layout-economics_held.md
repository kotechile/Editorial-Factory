---
title: "Prompt Caching: Your Prompt Layout Costs 30x More"
vertical: enterprise_ai_finops
meta_title: "Your Prompt Layout Costs 30x More Than It Should"
meta_description: "Same 50K-token agent context, 30x price gap. Why prompt layout — not model choice — decides whether you pay cache-hit or cache-miss rates, and how to fix it."
primary_keyword: "prompt caching"
secondary_keywords: ["prompt prefix caching", "cached input tokens"]
kind: evergreen
archetype: evergreen
evergreen: true
persona: enterprise_cai
one_big_thing: "The same agent context can bill 30 to 50 times dearer depending on prompt layout. Put every mutable field at the end of the prompt, or you forfeit the cache discount on every single call."
date: 2026-12-03
slug: prompt-caching-layout-economics
---

<!-- lead -->
Your agent's 50,000-token context costs $0.044 per million tokens when it hits DeepSeek's cache and $1.32 when it misses — a 30x difference decided not by which model you chose, but by where you placed one dynamic field in the prompt. [1] One timestamp in the wrong spot turns every repeated call into a full-price call.

<!-- tldr -->
## At a glance
Prompt prefix caching lets a provider reuse work it already did on the unchanged start of your prompt. This piece shows enterprise FinOps teams the three provider contracts that set the discount, and the layout rule that decides whether they collect it at all.

<!-- tension -->
## The big picture: how the cache became a priced contract

Prefix caching arrived in three phases, and the dates matter because they explain why the pricing now differs so widely. Anthropic shipped explicit cache breakpoints in mid-2024, making the feature opt-in. OpenAI followed by making caching automatic with a 50% discount on eligible input. [3] Now all major providers price cache hits and misses as separate line items, and prices throughout this piece are stated as of 2026-12-03. [1]

The mechanism underneath is always the same. As a model reads your prompt, it computes key-value (KV) states — the intermediate memory of each token it has already processed — and prefix caching lets the provider reuse those states instead of recomputing them. The reuse only works while the start of the prompt is byte-for-byte identical between calls.

That is why the cache punishes one specific team: any team whose template interleaves static instructions with mutable content. A timestamp, a retrieval result or a per-request user ID placed before the long static context splits the prefix, and the discount evaporates on every call after it. I keep coming back to how cheap the fix is — the failure is a field sitting three lines too early, not a workload problem.

## By the numbers
- DeepSeek's peak cache-hit rate for deepseek-flash is $0.006 per million tokens, against $0.30 on a miss. [1]
- An Anthropic cache read costs 10% of base input price; a 1-hour entry costs 2x base to write. [2]
- OpenAI keeps inactive in-memory cache entries alive roughly 5 to 10 minutes. [3]

<!-- tactical-insight -->
## What I'd watch: three contracts and one rule

Each provider's contract sets a different trap, so the layout has to be built for the one you bill on. Anthropic charges 10% of base input price for cache reads, and a premium to write: 25% more than base input for the default 5-minute TTL — time-to-live, how long the entry survives — or 2x for a 1-hour TTL. [2] OpenAI caches automatically for prompts above the minimum threshold, discounts cached input by up to 95% depending on the model, and keeps in-memory entries alive roughly 5 to 10 minutes of inactivity, up to 24 hours on retention settings. [3] DeepSeek bills peak-rate input at $0.006 per million tokens on a cache hit versus $0.30 on a miss for deepseek-flash — a 50x delta — and $0.044 versus $1.32 for deepseek-v4-pro. [1]

The spread tells the FinOps lead where the decision sits. Anthropic makes you mark breakpoints explicitly and pay for writes; OpenAI caches silently but evicts fastest; DeepSeek's hit-and-miss pricing makes a cold cache the most expensive mistake in the stack. Choose the provider whose cache contract your traffic pattern can satisfy, not the one with the biggest headline discount.

One rule carries almost all the value: static first, dynamic last. Everything that never changes between calls — system instructions, tool definitions, reference documents, few-shot examples — goes at the start. Everything that does change — retrieved chunks, timestamps, user content, the growing conversation tail — goes after the last static block. Think of the static prefix as shelf space you pay for once and reuse all day; every item you shuffle onto that shelf forces a fresh write.

Two gotchas break this in practice. First, an automatically injected field like a request UUID placed anywhere inside the static section silently splits the prefix, so audit your serialized template, not your source code. Second, changing anything upstream of your breakpoint invalidates everything downstream of it — rotate instructions before the breakpoint you cache, or expect one write premium per rotation instead of one per day.

<!-- nuanced-takeaway -->
## The catch

The discount is not self-serve. Confirm it is landing by reading the usage fields every provider returns — `cache_read_input_tokens` on Anthropic, `cached_tokens` on OpenAI — because the provider will not tell you when the cache misses. A dashboard rule belongs in your FinOps sheet: if cached share of input tokens falls under 70% on a workload with stable context, the layout is broken — fix the template before you touch model choice or batch scheduling, because no other lever pays 30x. [1]

My reading, held loosely: the trap is that a layout can pass every functional test and still bill at miss rates for months, since the agent answers correctly either way and only the invoice knows. The 70% threshold is the cheapest alarm you will ever install.

## Sources
- [1] DeepSeek, "Models & Pricing" — https://api-docs.deepseek.com/quick_start/pricing
- [2] Anthropic, "Prompt caching" — https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
- [3] OpenAI, "Prompt caching" — https://platform.openai.com/docs/guides/prompt-caching
