---
title: "The Error That Outlives Its Step"
slug: the-error-that-outlives-its-step
kind: evergreen
archetype: evergreen
evergreen: true
vertical: agentic_resilience_failure
persona: infra_engineer
date: 2026-12-09
summary: "A wrong tool output that stays in context poisons every later step, and nothing alerts you. Verify and compact intermediate outputs at the boundary before the next step reads them."
sources:
  - https://arxiv.org/html/2503.13657v3
  - https://research.trychroma.com/context-rot
  - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
---

<!-- internal-links -->

A data-pipeline agent gets an error back from a failed service call at step 4. It writes its own reading of it into the record — "the customer record was archived, skipping" — when the record was fine and the call just timed out. A retry at step 5 succeeds. Steps 6 through 20 still read "archived" and act on it. Nothing crashed. No alarm fired. The run reports success, and the report is wrong.

Because agent chains keep their whole working history in one shared record, the error that costs most is not a crash. A wrong value enters the record, and every later step treats it as settled truth. The finding is simple: the shared record, not the model, is where the error lives. So the check belongs where each tool output becomes shared state.

This is context poisoning, and it is the failure a checkpoint layer will not catch. A checkpoint protects a run that dies; this run never died — it went on living with bad state. The fix is a rule at the edge: no raw tool output becomes lasting state until it is checked, re-read from the source, or cut down to a summary.

I read the trace evidence first, because it settles whether this kind of break is rare or built in. It is built in. In March 2025 a research team published a taxonomy drawn from more than 1,600 real execution traces across 7 agent frameworks (revised October 2025). It catalogs 14 failure modes in three groups: system design issues, breakdowns in the flow of information between agents, and weak task checks [1]. The second group is exactly the one above — agents working from state that is stale, wrong, or never passed on. The same study ran a fix: better agent role specs alone lifted one framework's success rate by 9.4%, same prompt, same model [1]. Improving the role specs bought 9.4% on its own, on one framework with one model. That is evidence the handed-down state matters more than the model, not a settled verdict about every chain — but it points the same way. What the model was handed was.

**By the numbers:**

- 1,600+ annotated traces across 7 agent frameworks, yielding 14 failure modes in 3 groups
- 18 models tested in July 2025; accuracy fell as input grew, even on tasks where length was the only variable
- A sub-agent can explore tens of thousands of tokens and return a summary of just 1,000–2,000 — raw, unproven state never reaches the next step

## Why the damage compounds

You might expect a long record to be harmless — the model can just skip old noise. The measurements say no. Chroma ran 18 models through simple retrieval tasks at growing input lengths [2]. Output quality fell as input grew, in ways that were not smooth. Adding unrelated filler hurt more than the length alone. A poisoned record is twice cursed: it is wrong, and every extra turn makes the model worse at seeing it is wrong.

Anthropic's engineering team says the same thing from the production side, in guidance published September 2025: as tokens pile up, recall falls — a rot they see in all models — so context must be spent like a scarce budget, not treated as free memory [3].

Put the two together and the chain is short. One unproven output enters context. The next step builds on it. The wrong claim gets "reasoned toward," which makes it stickier than a raw error would be. Context keeps growing, recall keeps falling, and the odds of the model catching its own mistake drop with every turn.

## The call: trust-and-continue vs verify-at-boundary

Here is the choice as I make it, and the choice this article exists to settle. When step 4 returns a tool result, does step 5 get to read it raw?

**Trust-and-continue** is the default every agent loop ships with: the result lands in the record, the next step reads the record. It is free, and it is how one bad value at step 4 steers step 20.

**Verify-at-boundary** starts from a different premise: each tool output is untrusted. Before it enters lasting state, one of three things happens:

1. **A hard check.** The output has a shape you can assert on — a status code, a row count, a schema. Assert it. You already check what your tools take in; check what they give back too. A "200" with an empty body is not a pass.
2. **A re-read.** For values that matter downstream — IDs, amounts, states — have the next step read them from the source of truth, not the record. The record quotes the claim; the database *is* the claim.
3. **A short return.** This is what the sub-agent pattern does: one agent digs through tens of thousands of tokens and hands back a brief summary [3]. Isolation is a poison filter, not just a token trick.

None of this needs a new framework. My rule is blunt: raw tool output is never lasting state. It gets checked, re-read, or condensed — or it does not get carried forward.

## What this does not fix

I would not mistake this for a checkpoint layer — that gap is real and it matters. If your run dies at step 9 of 10, you still want durable state and safe retries, so a timeout at step 8 does not force a full restart ([snapshot recovery is that other half](/agent-crash-snapshot-recovery-cost/)). Checkpoints answer "what happens when the run dies." Edge checks answer "what happens when the run keeps going on bad state." You need both; each leaves the other wide open.

It also does not catch a wrong value that is well-formed and costly to re-read. For those, the honest fix is a smaller blast radius: run the later steps in a fresh sub-agent that receives only the checked summary, and limit what any one step can poison.

## The takeaway

Reading traces after the run is forensics, not resilience. By the time you open the log, the error has been quoted, reasoned toward, and acted on ten times. The working rule is one line: every tool output starts as untrusted input until an assertion, a re-read, or a condensed return replaces it, and the raw record stays out of the reasoning path. The cheapest place to stop a wrong value is before the next step reads it — because after that, it is no longer an error. It is the context.

## Sources

- [1] Cemri et al., "Why Do Multi-Agent LLM Systems Fail?", arXiv:2503.13657v3, revised 2025-10-26 — https://arxiv.org/html/2503.13657v3
- [2] Hong, Troynov & Huber, "Context Rot: How Increasing Input Tokens Impacts LLM Performance", Chroma technical report, 2025-07-14 — https://research.trychroma.com/context-rot
- [3] Anthropic Engineering, "Effective context engineering for AI agents", 2025-09-29 — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
