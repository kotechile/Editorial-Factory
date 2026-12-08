---
title: "DoorDash Cut AI Search Costs 98%"
vertical: enterprise_tech_leadership
kind: news
persona: eng_leader
one_big_thing: "DoorDash moved AI grounding out of the model vendor's interface into a shared gateway and cut search costs by more than 98% with accuracy intact. The savings live in the seam, not the model."
date: 2026-12-08
slug: doordash-cut-ai-search-costs-98
---

<!-- lead -->
DoorDash found that most of its AI search bill was a design choice, because the expensive part was the wiring, not the model. Its platform team pulled evidence retrieval out of the vendor's program interface (API) and into a gateway the company runs itself. Search costs fell by more than 98%, and accuracy held [1]. That return on investment came from an interface change, not a model upgrade.

<!-- tldr -->
## At a glance
DoorDash's GenAI platform team rebuilt query-intent grounding, the step where a model fetches outside evidence, behind a shared gateway that separates retrieval from reasoning. In its own evaluation, search costs fell by more than 98% while accuracy matched or beat the vendor's built-in search [1].

<!-- tension -->
## The bill hid inside the call
The easy way to give a language model live evidence is to let the vendor's search run inside the request. One call goes out, one answer comes back. Nothing in between is visible, and that is the trap [1]. It suits a chat window. It is costly in a production pipeline.

DoorDash's team named three costs of that coupling. Two agents asking the same question pay for two searches, because there is nowhere to intercept a query. Per-query cost and latency stay invisible. And swapping models or reacting to a price change means rewriting the integration [1].

The fix was Decoupled Search Grounding, a shared gateway built on MCP (the Model Context Protocol many agent tools now speak) [1]. The gateway sits between the agents, the reasoning model, and a registry of swappable search providers. Which provider to call, when to fall back, how deep to search, and how to cache — each of those became configuration rather than code [1]. The cache is shared, so it warms faster as more workloads route through it. The reasoning model never changed. The cost still collapsed.

## By the numbers
- **98% lower search cost:** The evaluation matched the vendor's built-in search accuracy at a fraction of the price [1].
- **99.4% cache hit rate:** Warm-cache search cost fell to $0.0045 per 1,000 queries from $0.7385 [1].

<!-- tactical-insight -->
## Where this bites
The teams closest to this problem now treat retrieval depth, the number of evidence results a model sees, as a knob they own [1]. DoorDash measured it on SimpleQA, a short-answer benchmark built from simple questions. Going from 2 results to 6 lifted average accuracy from 78.7% to 84.9%. Pushing to 10 added only 0.6 points more [1]. So depth 6 is an evidence-backed default, with a clear trade against speed or cost.

The gateway also exposed a behavioural cost nobody budgets for. On HotpotQA, Claude Sonnet 4 running the vendor's search ignored an explicit "answer only" instruction 78.1% of the time [1]. Its answers opened with "Based on the search results…", which broke the parsers downstream. Evidence delivered as a structured tool response did not trigger that [1]. Coding agents are drifting the same way. Mistral's newest agent, Vibe, is pitched at large existing codebases rather than fresh scaffolds [2]. The industry's attention is moving from which model you rent to what sits around it.

<!-- nuanced-takeaway -->
## The catch
This is one production workload, not a law of economics. The evaluation set (the slice of traffic the numbers come from) is DoorDash's own query traffic, and the baseline is one named model-and-vendor pair. The result also leans on third-party search vendors whose prices can move. The team's own words: "the durable result is the interface, not the price point" [1]. Questions needing several steps of reasoning benefit less than simple lookups [1]. And the seam has its own bill — [a shared MCP layer that picks the wrong tools](/your-mcp-mandate-ships-100-wrong-tool-risk/) ships wrong-tool risk on every call, so the control that cut the cost has to be governed like any other production path.

## Sources
- [1] DoorDash Engineering (Swaroop Chitlur, Sudeep Das), "How DoorDash Reduced LLM Search Costs by 98% Without Losing Accuracy", 2026-11-30 — https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/
- [2] Mistral AI, "Vibe — the coding agent for chonky codebases", product page observed 2026-12-05 — https://mistral.ai/products/vibe/
