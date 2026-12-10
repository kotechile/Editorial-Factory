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
---

<!-- lead -->

# Your Agent Context: The 124k-Token Scaffolding Bill

A tool list can weigh 124,000 tokens per request before the model reasons about a single task. That number is measured, not guessed. A study posted December 8 found tool catalogs of 60 to 443-plus definitions — built for the Model Context Protocol (MCP), the standard plug-in format that lets an agent call outside tools, and for shipped software kits — inflating a prompt by up to that figure [1].

The obvious fix backfires. Cut the definitions you do not need for this query, and you break the prefix cache — the discount a provider gives when the front of your prompt stays the same between requests. Across 1,610 live Claude Code 2.1.325 sessions, the per-query cut multiplied cache-write costs by 2 [1]. The agent that kept its whole tool list and reached it through a search layer held 96.2% accuracy at $0.029 per task [1]. Its prompt was bigger. Its bill was smaller.

<!-- tldr -->

## At a glance

Three December papers price the hidden cost of agent scaffolding — tool catalogs and memory pipelines that colonize the context window — and converge on one rule for architects: never delete what a pointer can bring back.

<!-- tension -->

## Two taxes, one mechanism

The timeline is short. On December 8, the Tool-Prune study measured the front door: what a fat tool catalog does to every request [1]. On December 9, a second team priced the back door — Multi-Granular Tree Memory, a design for long-term agent memory [2]. A third paper, Recoverable Context Compression, also posted December 8, named the mechanism the first two share [3]. I read the three abstracts side by side before I saw the join, and it is a single defect wearing three costumes.

Start with the memory tax. Multi-Granular Tree Memory reached leading judge scores on the LoCoMo, LongMemEval-s and MemEye memory tests while spending at most 22.3% of the write-stage tokens — the tokens burned creating memory entries, before the agent reads anything back — that comparably accurate memory systems spend [2]. Read that figure the other way: a pipeline you might run today spends roughly four and a half times the tokens to write what this design writes. That inversion is my reading of one number, not a new measurement. It is still the right reading, because those write tokens are context the agent later pays to read.

The compression paper supplies the shared mechanism. Agents whose message history outgrows the window get context managers that shrink the working set. Compression-only managers are fast and permanent: the original messages are gone. The paper's answer is to store whatever it removes under a pointer that a single load call resolves [3]. On four long-horizon tests — SWE-bench Verified, SWE-bench Pro, TerminalBench 2 and BrowseComp-Plus — that design beat the strongest irrecoverable baseline on all four, with the largest gains where observations are ephemeral [3]. A web page read once cannot be read again if you folded it away.

Tool-Prune's losers fail the same test. A cut tool definition is gone, and re-adding it invalidates the cache, which is what doubled the write bill in those 1,610 sessions [1]. What looked like saving was spending.

<!-- tactical-insight -->

## The one-load audit

The people closest to this — the authors of all three papers, and the architects running agents in production — are converging on the same operational question, and it is the question that answers the open one next. Wherever something leaves an agent's context, ask: can the original be back in one load?

Run it down the list. A pruned tool list: no. A search layer in front of a whole tool list: yes — that is the design that held 96.2% accuracy at $0.029 per task [1]. A compressed history: no, the tokens are gone. A pointer-backed eviction: yes. A memory system that atomizes turns into entries: partly, because nuance dies at write time — which is exactly why the write-stage token count, not just the judge score, belongs in the evaluation [2]. My own next step is to re-cost our agent stack with that question on every eviction point, because it catches the failure class before a benchmark does.

<!-- nuanced-takeaway -->

## By the numbers

- Tool catalogs of 60 to 443-plus definitions can inflate a prompt by up to 124,000 tokens per request [1].
- Per-query tool pruning multiplied cache-write costs by 2 across 1,610 live Claude Code 2.1.325 sessions [1].
- Multi-Granular Tree Memory spent at most 22.3% of the write-stage tokens of comparably accurate memory systems [2].

## The catch

The catch is that the loss is invisible when it happens. The agent answers. The trace looks clean. The gap shows up only on the long horizon — a terminal task, a multi-hop lookup, a session that outlives the window [3]. Three budget lines most teams still price as "the model" are scaffolding: the tool definitions riding in every prompt, the tokens a memory pipeline burns writing entries, and the tokens a context manager spends compressing what a pointer could have preserved. The papers do not dispute that model tokens are getting cheaper. Their point runs the other way. As model tokens fall, the scaffolding share of the bill rises — and the scaffolding is where the accuracy leaks live. What I am watching now is whether the December numbers hold up as more teams publish write-stage costs, because the one-load test costs nothing to run and everything to skip.

## Sources

- https://arxiv.org/abs/2612.12523 — Tool-Prune (2026-12-08)
- https://arxiv.org/abs/2612.14626 — Multi-Granular Tree Memory (2026-12-09)
- https://arxiv.org/abs/2612.12493 — Recoverable Context Compression (2026-12-08)
