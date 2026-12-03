---
title: "Your Prompt Layout Costs 30x More"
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
Your agent's 50,000-token context costs $0.044 per million tokens when it hits DeepSeek's cache. Miss it, and the same tokens bill at $1.32 — 30 times more. [1] The gap is not set by model choice. It is set by where one dynamic field sits in your prompt. Most caching budgets are being spent on misses caused by layout.

<!-- tldr -->
## At a glance
Prompt caching lets a provider reuse the math it already did on the unchanged start of your prompt. This piece shows FinOps teams the three provider contracts that set the discount, and the one layout rule that decides whether they ever collect it.

<!-- tension -->
## The cache is a contract, not a feature
Prefix caching arrived in three waves. Anthropic shipped explicit cache markers in mid-2024. OpenAI then made caching automatic. Now every major provider bills cache hits and misses as separate lines on the same invoice. [2] The mechanism is always the same. The model saves its state for the unchanged start of your prompt, and reuses it on the next call.

Who does it hurt? Any team whose prompt mixes static instructions with mutable content. A timestamp, a search result or a per-request ID placed before the long static context splits the prefix. The discount then vanishes on every call. The cache only pays teams that keep the start of their prompts stable.

## What each provider charges
Three contracts matter. All come from the providers' own price pages, as of 2026-12-03.

- **Anthropic** charges 10% of base input price for a cache read. Writing the cache costs a premium: 25% more than base input for a five-minute entry, or 2x for a one-hour entry. [2]
- **OpenAI** caches on its own, with no code change. Cached input is discounted by up to 95%, and an idle entry lives five to ten minutes — longer on some models. [3]
- **DeepSeek** bills peak input at $0.006 per million tokens on a hit and $0.30 on a miss for deepseek-flash. That is a 50x gap. For deepseek-v4-pro it is $0.044 versus $1.32. [1]

The spread tells the FinOps lead the real decision. The biggest discount sits with the cheapest baseline, but each contract demands a different kind of stability. Anthropic makes you mark the cache point yourself and pay to write. OpenAI caches silently but clears fastest. DeepSeek's miss price makes a cold cache the costliest mistake in the stack. Pick the provider whose contract your traffic can actually satisfy.

## The layout rule
One rule carries almost all the value: static first, dynamic last. Anything that never changes — system instructions, tool definitions, reference documents, examples — goes at the start. Anything that does — retrieved chunks, timestamps, user text, the growing chat tail — goes after the last static block.

Two traps break this in practice. First, an auto-filled field like a timestamp or request ID can sit inside the static section and silently split the prefix. Audit the template that is actually sent, not the code that builds it. Second, changing anything above your cache point wipes everything below it. Rotate instructions at the start of the cache window, or expect one write premium per change instead of one per day.

Confirm the discount is landing by reading the usage fields each provider returns. Then put a rule in the FinOps sheet: if fewer than 70% of input tokens are cached on a workload with stable context, the layout is broken. Fix the template before you touch model choice or batch scheduling. No other lever pays 30x.

<!-- by-the-numbers -->
## By the numbers
- **50x price gap:** The spread between DeepSeek's peak cache-hit and cache-miss input rates for deepseek-flash ($0.006 vs $0.30 per million). [1]
- **10% of base input:** What an Anthropic cache read costs, against 2x base to write a one-hour cache entry. [2]
- **5 to 10 minutes:** How long an idle OpenAI cache entry survives before it is cleared. [3]

<!-- internal-links -->

## Sources
- [1] DeepSeek, "Models & Pricing" — https://api-docs.deepseek.com/quick_start/pricing
- [2] Anthropic, "Prompt caching" — https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
- [3] OpenAI, "Prompt caching" — https://platform.openai.com/docs/guides/prompt-caching
