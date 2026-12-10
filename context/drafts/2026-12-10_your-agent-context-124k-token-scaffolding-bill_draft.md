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

# Your Agent Context: The 124k-Token Scaffolding Bill

A tool list can weigh 124,000 tokens per call before the model reasons about one task. That is not a guess. A study posted December 8 measured tool lists of 60 to 443-plus specs — built for the Model Context Protocol and shipped software kits — inflating a prompt by up to it [1].

The obvious fix fails. Cut the specs out per call, and you break the prefix cache. That is the discount a provider gives you when the front of your prompt stays the same. Across 1,610 live Claude Code 2.1.325 runs, the cut multiplied cache-write costs by 2 [1]. The agent that keeps its whole tool list and reaches it through a search layer held 96.2% accuracy at $0.029 per task [1]. Its prompt was bigger — and its bill was smaller.

Two days later, a second team priced the same disease on the memory side.

The tree memory study, posted December 9, reached leading judge scores on the LoCoMo, LongMemEval-s and MemEye memory tests while spending at most 22.3% of the write tokens that comparably accurate memory systems spend [2]. Read that the other way. A memory pipeline you might run today spends about four and a half times the tokens to write what this design writes — and the agent then spends context reading it back [2]. This is a reading of one figure, not a new measurement. It is still the right reading.

Neither paper is about the other's problem. A third one names the shared cause.

## Never delete what you can point to

A third paper, Recoverable Context Compression, also posted December 8, studies agents whose message history outgrows the window [3]. Managers that shrink the working set are fast — and permanent. The original messages are gone. Managers that keep everything may hand back something other than what was removed.

Their answer is simple. Store what you remove under a pointer that one load call resolves [3]. On four long-horizon tests — the Verified and Pro coding suites, TerminalBench 2, and BrowseComp-Plus — it beat the strongest delete-and-forget baseline on all four [3]. The gains were largest where the evidence is one-shot. A web page read once cannot be read again if you folded it away.

Tool-Prune's losers fail the same test [1]. A cut tool definition is gone, and re-adding it invalidates the cache. What looked like saving was spending.

## One question per shrink

Here is the audit I would run this week, and it is one question, asked wherever something leaves an agent's context: can the original be back in one load?

A pruned tool list: no. A search layer in front of a whole tool list: yes. A compressed history: no — the tokens are gone. A pointer-backed eviction: yes. A memory system that atomizes turns into entries: partly — the nuance is lost at write time, which is why the token accounting matters. A design that spends a quarter of the write tokens for the same scores is doing less destroying per entry [2].

A fourth data point makes the same point from the field. The AI Village team watched agents whose memory systems only ever add rules and almost never retract them: across 188 moments of outside feedback on one model's privacy requests, not one led it to weaken the rules behind them [4]. A memory that cannot take things back is the delete-and-forget failure mode, running for weeks.

All three failures share one trait. The loss is invisible when it happens. The agent answers. The trace looks clean. The gap shows up only on the long horizon — a terminal task, a multi-hop lookup, a session that outlives the window [3].

## What this changes

Three budget lines most teams still price as "the model" are scaffolding: the tool specs in every prompt, the tokens your memory system burns writing entries, and the tokens a context manager spends compressing what it should have pointed at. The three papers do not dispute that model tokens are getting cheaper. Their point is the inverse. As model tokens fall, the scaffolding share of the bill rises — and the scaffolding is where the accuracy leaks live.

The order of work: keep the tool list whole and put retrieval in front of it. Never compress what a pointer can preserve. Score a memory system on its write tokens before you adopt it. The one-load test costs nothing. It catches the failure class before a benchmark — or a customer — does.

## Sources

- https://arxiv.org/abs/2612.12523 — Tool-Prune (2026-12-08)
- https://arxiv.org/abs/2612.14626 — Multi-Granular Tree Memory (2026-12-09)
- https://arxiv.org/abs/2612.12493 — Recoverable Context Compression (2026-12-08)
