---
title: "Your Agent's Direct Write: 17.9% Safe"
vertical: multi_agent_enterprise_fabric
persona: ai_architect
one_big_thing: "A probabilistic agent must not be the process that writes to a system of record: agents given direct control of live data environments safely complete 17.9% of incidents against 93.4% for a human, so the write path needs a code-side gate — and that same gate cuts token cost 98.7% in Anthropic's example."
date: 2026-12-02
slug: agents-write-path-17-9-safe
kind: evergreen
archetype: evergreen
evergreen: true
meta_title: "Your Agent's Direct Write: 17.9% Safe"
meta_description: "Agents with direct control of live data systems safely complete 17.9% of incidents against 93.4% for a human. Why the write path needs a code-side gate."
---

<!-- lead -->

Hand an agent direct control of a live data system and it safely completes 17.9% of incidents. A human doing the same jobs passes 93.4% [1]. That 75.5-point gap is the case for an anti-corruption layer — a fixed gate between the model and every write. The agent should never be the process that commits. And the gate, it turns out, is also the cheaper way to run tool access.

<!-- tldr -->

## At a glance

This is about where an agent's write lands. For anyone wiring agents to finance, payroll or stock systems, the evidence says the write path needs a fixed, code-side gate — not a tool call straight from the model. The same gate that catches bad writes also cuts token cost.

<!-- tension -->

## The write path is where agent reliability breaks

In July 2026, a test set of live data systems put autonomous agents in charge of real repairs. Across 848 runs, the best agent passed safety checks in 17.9% of cases. A human passed 93.4% [1]. Safety fell from 19.6% on easy cases to 7.6% on hard ones [1]. The harder the case, the wider the gap — and hard cases are the ones that reach a system of record.

The cause is structural. An agent is a chance writer: the same prompt can yield a valid call or a plausible near-miss. A second test, run in August 2025, found the same ceiling on the read side. Across 11 real tool servers built on the Model Context Protocol, the best model finished 43.72% of tasks, with Grok-4 at 33.33% and Claude-4.0-Sonnet at 29.44% [2]. If the best model stumbles on half of well-set tool tasks, it cannot be the last step before a write.

Where I land is this: the model should propose, never commit. Schema checks, idempotency keys and an audit trail sit in a fixed gate, and the agent proposes while the gate disposes. Anthropic's own engineering work points the same way, for a cost reason. When tool access moves from the model's context into code, one sample task dropped from 150,000 to 2,000 tokens — a 98.7% saving [3]. The gate that protects the record also stops the per-turn token tax.

## By the numbers

- **75.5 points:** The safe-repair gap between the human (93.4%) and the best agent (17.9%) on live data systems [1].
- **43.72%:** The task rate of the best model across 11 real tool servers, so the model cannot be the last check before a write [2].
- **150,000 → 2,000 tokens:** What one Anthropic sample task cost before and after tool access moved into code [3].

<!-- tactical-insight -->

## Where this bites:

Field notes keep landing on the same wound. In one case, four chained procurement agents booked purchase orders straight into the accounting system. A vendor link timed out, two agents stayed committed, and $410,000 of phantom stock needed manual scripts to undo [4]. In another, an insurer's claims agents hit a 25-year-old mainframe with direct data access and stalled it with lock fights. A message-bus gate then buffered 45,000 daily queries into batch updates [4].

The teams that fixed this did the same things, and I see no sign a model upgrade was the fix. They cut the agent's power to a proposal. They put schema checks between the proposal and the record. They made each write idempotent at the gate, so a retry cannot double-book. They kept the audit trail at the layer, where the model's own say-so is not proof.

The cue I track now is whether vendors ship the write gate as a default part. Anthropic's code-run pattern moves tool access out of the prompt [3]. If the next round of agent platforms does the same, the anti-corruption layer stops being a pattern you assemble by hand.

[Durable execution is not a transaction](/durable-execution-not-a-transaction/) covers the other half of this boundary — the state a durable journal and a gate must carry once you do mediate the write.

<!-- nuanced-takeaway -->

## The catch

The gate is not free, and the numbers have edges. The 17.9% comes from lab-built dirty systems under a fixed 50-turn budget, not your traffic. The human side of the compare is one expert, not a panel [1]. The 98.7% token figure is one worked sample from the vendor's own post, not a third-party count [3].

The way I weigh those edges: a strict gate also rejects valid-but-unusual writes, and someone has to triage them. If your agents only ever read, or the writes go to a system that can absorb a bad draft, the layer may be overhead. But for writes to records you cannot undo — a finance posting, a payment, a payroll run — the gap is too wide to bet on the model's judgment as the final gate.

<!-- internal-links -->

## Sources

- [1] Junming Chen, Junyang Jiang, Xu Chen, Zibo Liang and Kai Zheng, "DBA-Bench: A Production-Fidelity Benchmark for LLM-Based Database Operations Agents" (arXiv:2607.22165v1, 2026-07) — across 848 automated runs, Diagnosis/Outcome/Safe Pass at 32.7%/19.6%/12.4%; best automated Safe Pass 17.9% vs 93.4% human reference (75.5-point gap); Easy 19.6% → Hard 7.6% (https://arxiv.org/html/2607.22165v1)
- [2] Yuanhao Wu et al., "MCP-Universe: Benchmarking Large Language Models with Real-World Model Context Protocol Servers" (arXiv:2508.14704, 2025-08) — 11 real servers, 6 domains; GPT-5 43.72%, Grok-4 33.33%, Claude-4.0-Sonnet 29.44% overall success (https://arxiv.org/abs/2508.14704)
- [3] Anthropic Engineering, "Code execution with MCP" (2025-11) — in the worked example, tool mediation moved into code drops token usage from 150,000 to 2,000 tokens, a 98.7% saving (https://www.anthropic.com/engineering/code-execution-with-mcp)
- [4] Field notes — context/growth_os/customer-truth.md §multi_agent_enterprise_fabric: Anecdote 1 (four chained procurement agents, $410,000 phantom inventory from uncommitted reversals) and Anecdote 3 (message-bus gateway buffering 45,000 daily agent queries in front of a mainframe core)
