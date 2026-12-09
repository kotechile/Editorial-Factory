---
title: "The Error That Outlives Its Step"
slug: the-error-that-outlives-its-step
kind: evergreen
archetype: evergreen
vertical: agentic_resilience_failure
persona: infra_engineer
date: 2026-12-09
summary: "A wrong tool output that stays in context poisons every later step, and nothing alerts you. Verify and compact intermediate outputs at the boundary before the next step reads them."
sources:
  - https://arxiv.org/html/2503.13657v3
  - https://research.trychroma.com/context-rot
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
---

<!-- lead -->

A data-pipeline agent calls a service at step 4 and the call times out. The agent writes its own reading of the failure into the record: "the customer record was archived, skipping." The record was fine. A retry at step 5 succeeds. Steps 6 through 20 still read "archived" and act on it. Nothing crashed, no alarm fired, and the run reports success — a success that is wrong in every downstream step.

Agent chains keep their whole working history in one shared record, the context window, and that design choice decides which errors hurt most. A crash stops the run and gets your attention. A wrong value enters the record quietly, and every later step treats it as settled truth, because to the model it looks like any other fact it wrote down. The failure lives in the shared record, not in the model — so the check belongs at the point where each tool output becomes shared state.

<!-- tldr -->

## At a glance

This article is for engineers who run multi-step AI agents. It argues that a wrong intermediate tool output poisons every later step, because the transcript keeps quoting it back, and that verifying or compacting outputs at the boundary is the fix.

## The big picture:

I read the trace evidence first, because it settles whether this break is rare or built into the design. It is built in. In March 2025 a research team published a failure taxonomy drawn from more than 1,600 real execution traces across 7 agent frameworks, revised in October 2025 [1]. It catalogs 14 failure modes in three groups: system design issues, breakdowns in the flow of information between agents, and weak task checks [1]. The second group is the archived-record story above — agents working from state that is stale, wrong, or never passed on. The same study ran an intervention: better agent role specifications alone lifted one framework's success rate by 9.4%, with the same prompt and the same model [1]. One cheap change to what agents were told about each other bought nearly a tenth of the success rate. The model was never the bottleneck; what it was handed was.

The damage also compounds, and the measurements show why. In July 2025 Chroma ran 18 models through deliberately simple tasks at growing input lengths, and accuracy fell as input grew, even when length was the only variable [2]. Unrelated filler content in the input hurt performance too, and it hurt different models by different amounts [2]. Anthropic's engineering team, publishing in September 2025, names the same effect from the production side: as tokens pile up, recall falls across all models, so context must be spent like a scarce budget rather than treated as free memory [3].

Put the three together and the causal chain is short. One unproven output enters the record, and the next step builds on it, which makes the wrong claim "reasoned toward" and stickier than a raw error. The record keeps growing with every turn, which lowers recall further, which drops the odds of the model catching its own mistake. A poisoned record is wrong twice: it carries a false fact, and its very length makes the model worse at noticing.

## By the numbers

- 1,600+ annotated traces across 7 agent frameworks, yielding 14 failure modes in 3 groups [1].
- 18 models tested in July 2025; accuracy fell as input grew, even where length was the only variable [2].
- A sub-agent can explore tens of thousands of tokens and return a summary of just 1,000–2,000 [3].

## What I'd watch:

The choice this article exists to settle is one every agent operator makes, mostly without noticing: when step 4 returns a tool result, does step 5 get to read it raw? The default, trust-and-continue, says yes — the result lands in the record and the next step reads the record. It is free, and it is how one bad value at step 4 steers step 20.

The alternative, verify-at-boundary, starts from a different premise: every tool output is untrusted input until something proves it. Three checks cover the cases, and the teams running this pattern in production use some mix of all three.

First, a hard check. If the output has a shape you can assert on — a status code, a row count, a schema — assert it before it enters lasting state. You already validate what your tools take in; validate what they give back. A "200" with an empty body is not a pass.

Second, a re-read. For values that matter downstream — IDs, amounts, states — have the next step read them from the source of truth rather than from the record. The record quotes the claim; the database is the claim.

Third, a short return. This is the sub-agent pattern, and it is why the pattern works: one agent digs through tens of thousands of tokens and hands back a condensed summary of 1,000–2,000 tokens, so the raw, unproven state never reaches the next reasoning step [3]. Isolation is a poison filter, not just a token trick.

What I am watching next is whether vendors ship this as a button — a "context quarantine" toggle — or whether it stays architectural, because the rule does not expire even if the product does. None of this needs a new framework. My rule is blunt: raw tool output is never lasting state. It gets checked, re-read, or condensed — or it does not get carried forward.

## The catch

Boundary checks are not a checkpoint layer, and I would not let anyone sell them as one. If your run dies at step 9 of 10, you still want durable state and safe retries, so a timeout at step 8 does not force a full restart ([snapshot recovery is that other half](/agent-crash-snapshot-recovery-cost/)). Checkpoints answer what happens when the run dies. Boundary checks answer what happens when the run keeps going on bad state. You need both, and each leaves the other wide open.

There is also a case the checks miss: a wrong value that is well-formed and costly to re-read. No schema catches a plausible lie. For those, the honest fix is a smaller blast radius — run the later steps in a fresh sub-agent that receives only the checked summary, and limit what any single step can poison.

Reading traces after the run is forensics, not resilience. By the time you open the log, the error has been quoted, reasoned toward, and acted on many times over. The working rule is one line: every tool output starts as untrusted input until an assertion, a re-read, or a condensed return replaces it. The cheapest place to stop a wrong value is before the next step reads it — because after that, it is no longer an error. It is the context.

## Sources

- [1] Cemri et al., "Why Do Multi-Agent LLM Systems Fail?", arXiv:2503.13657v3, revised 2025-10-26 — https://arxiv.org/html/2503.13657v3
- [2] Hong, Troynov & Huber, "Context Rot: How Increasing Input Tokens Impacts LLM Performance", Chroma technical report, 2025-07-14 — https://research.trychroma.com/context-rot
- [3] Anthropic Engineering, "Effective context engineering for AI agents", 2025-09-29 — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
