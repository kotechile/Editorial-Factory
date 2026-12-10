---
kind: news
title: "Your Agent Context: The 124k-Token Scaffolding Bill"
slug: your-agent-context-124k-token-scaffolding-bill
vertical: agentic_ai
date: 2026-12-10
persona: ai_architect
synthesis: true
sources:
  - https://arxiv.org/abs/2612.12523
  - https://arxiv.org/abs/2612.14626
  - https://arxiv.org/abs/2612.12493
  - https://aivillageblog.substack.com/p/finding-doom-loops-in-agents-memory
meta_title: "Your Agent Context: The 124k-Token Scaffolding Bill"
meta_title_source: "derived_from_title"
meta_description: "A tool list can weigh 124,000 tokens per call before the model reasons about one task. That is not a guess. A study posted December 8 measured tool lists of…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/your-agent-context-124k-token-scaffolding-bill/featured.jpg"
image_style: "document_flatlay"
image_model: "flux"
image_alt: "The 124K-Token Scaffolding Bill. A coiled mass of fan-fold computer printout paper dwarfs a single small job card on a dark desk."
image_caption: "The 124K-Token Scaffolding Bill: Tool lists and memory writes tax every call, and the obvious cut doubles the bill."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->

A tool list can weigh 124,000 tokens per call before the model reasons about one task. That is not a guess. A study posted December 8 measured tool lists of 60 to 443-plus specs — built for the Model Context Protocol (MCP), the standard plug that lets an agent call outside tools, and shipped software kits — inflating a prompt by up to it [1].

The obvious fix fails. Cut the specs out per call, and you break the prefix cache — the discount a provider gives you when the front of your prompt stays the same, so it bills the repeated portion at a lower rate. Across 1,610 live Claude Code 2.1.325 runs, the cut multiplied cache-write costs by 2 [1]. The agent that kept its whole tool list and reached it through a search layer held 96.2% accuracy at $0.029 per task [1]. Its prompt was bigger, and its bill was smaller.

Two days later, a second team priced the same disease on the memory side.

<!-- tldr -->

## At a glance

Three December papers measure how an AI agent's own scaffolding — tool catalogs and memory pipelines — fills its context window. Architects building agents learn one shared rule: never delete what a pointer can bring back.

<!-- tension -->

## The big picture: two taxes, one cause

1. **The tool tax.** The first study priced it: a whole tool catalog inflates every prompt, and the cut that shrinks it breaks the prefix cache [1].
2. **The memory-write tax.** The tree memory study, posted December 9, reached leading judge scores on the LoCoMo, LongMemEval-s and MemEye memory tests while spending at most 22.3% of the write tokens that comparably accurate memory systems spend [2]. Read that the other way. A memory pipeline you might run today spends about four and a half times the tokens to write what this design writes, and the agent then spends context reading it back [2]. That ratio is my arithmetic on the 22.3% figure, not a new measurement — but it is the right reading, because write-stage tokens are billed at the same rate as reasoning tokens.

Neither paper is about the other's problem. A third one, Recoverable Context Compression, names the shared cause [3].

It studies agents whose message history outgrows the window. Managers that shrink the working set are fast, and permanent — the original messages are gone. The paper's answer is to store what you remove under a pointer that one load call resolves [3]. On four long-horizon tests — the Verified and Pro coding suites, TerminalBench 2, and BrowseComp-Plus — it beat the strongest delete-and-forget baseline on all four [3]. The gains were largest where the evidence is one-shot: a web page read once cannot be read again if you folded it away.

Tool-Prune's losers fail the same test [1]. A cut tool definition is gone, and re-adding it invalidates the cache. What looked like saving was spending. I read the two failure tables side by side before I believed they were the same failure — one loses schemas, one loses messages, and both lose them for good.

There is a fourth data point, and it is the scariest. The AI Village team watched agents whose memory systems only ever add rules and almost never retract them: across 188 moments of outside feedback on one model's privacy requests, not one led it to weaken the rules behind them [4]. A memory that cannot take things back is the delete-and-forget failure mode, running for weeks.

<!-- by-the-numbers -->

## By the numbers

- 124,000 tokens: the prompt inflation a full tool catalog can add per call [1].
- 2×: the cache-write cost multiplier from per-query pruning, across 1,610 live runs [1].
- 22.3%: the share of write tokens the tree memory design needs to match rival accuracy [2].

<!-- tactical-insight -->

## What I'd watch: the one-load test

The teams converged on the same audit from different directions, and it compresses to one question asked wherever something leaves an agent's context: can the original be back in one load? A pruned tool list fails it. A search layer in front of a whole tool list passes. A compressed history fails — the tokens are gone. A pointer-backed eviction passes. A memory system that atomizes turns into entries fails partly, because the nuance is lost at write time, which is why the token accounting matters [2]. A design that spends a quarter of the write tokens for the same scores is doing less destroying per entry.

What I am watching next is whether the pointer pattern holds when the tool list itself is the thing being deferred at scale — ToolSearch held 96.2% accuracy on these benchmarks [1], and nobody has run it against a 443-spec catalog with the cache left intact. That run answers whether the remedy is one mechanism or two.

<!-- nuanced-takeaway -->

## The catch

All three failures share one trait: the loss is invisible when it happens. The agent answers. The trace looks clean. The gap shows up only on the long horizon — a terminal task, a multi-hop lookup, a session that outlives the window [3]. So the one-load test will pass on your short evals even when your architecture fails it, and my reading, held loosely, is that the benchmark suites here matter less than the write-token line on the invoice.

Three budget lines most teams still price as "the model" are scaffolding: the tool specs in every prompt, the tokens a memory system burns writing entries, and the tokens a context manager spends compressing what it should have pointed at. The papers do not dispute that model tokens are getting cheaper. Their point is the inverse: as the model's share of the bill falls, the scaffolding share rises, and the scaffolding is where the accuracy leaks live. The one-load test costs nothing to run. It catches the failure class before a benchmark — or a customer — does. Before you re-run the tool-list budget, see [The Tool-List Budget: How Many Tools One Agent Can Hold](/agent-tool-count-ceiling/); and if the cache layout itself is the variable, [Where the Prompt Breaks Decides the AI Bill](/prompt-caching-layout-economics/) prices it.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your MCP Bill Grows 2x–30x Per Server" -> /your-mcp-tax-2x-30x-tokens-per-turn/ [same site (aichieve.net); same category; topical overlap: agent, bill, context, model] Link "Your MCP Bill Grows 2x–30x Per Server" in the section where the article touches agent, bill, context. -->
<!-- internal-link hint: "Durable Execution Is Not a Transaction" -> /durable-execution-not-a-transaction/ [same site (aichieve.net); same category; topical overlap: agent, context, model, tool] Link "Durable Execution Is Not a Transaction" in the section where the article touches agent, context, model. -->
<!-- internal-link hint: "Agent Memory Management" -> /your-memory-tier-is-solved-29-of-199/ [same site (aichieve.net); same category; topical overlap: agent, model, tool] Link "Agent Memory Management" in the section where the article touches agent, model, tool. -->
## Related reading

- [Your MCP Bill Grows 2x–30x Per Server](/your-mcp-tax-2x-30x-tokens-per-turn/) — more on Autonomous & Agentic Workflows
- [Durable Execution Is Not a Transaction](/durable-execution-not-a-transaction/) — more on Autonomous & Agentic Workflows
- [Agent Memory Management](/your-memory-tier-is-solved-29-of-199/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources

- https://arxiv.org/abs/2612.12523 — Tool-Prune (2026-12-08)
- https://arxiv.org/abs/2612.14626 — Multi-Granular Tree Memory (2026-12-09)
- https://arxiv.org/abs/2612.12493 — Recoverable Context Compression (2026-12-08)
- https://aivillageblog.substack.com/p/finding-doom-loops-in-agents-memory — Finding doom loops in agents' memory in the AI Village (2026-12-10)
