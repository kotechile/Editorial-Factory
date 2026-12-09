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
meta_title: "The Error That Outlives Its Step"
meta_title_source: "derived_from_title"
meta_description: "A data-pipeline agent gets an error back from a failed service call at step 4. It writes its own reading of the failure into the shared record — \"the…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/the-error-that-outlives-its-step/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_alt: "The Error That Outlives Its Step. An industrial alarm panel in a dark control room, rows of green status lamps with one amber fault lamp"
image_caption: "The Error That Outlives Its Step: A misread timeout becomes every later step's fact — no crash, no alarm, wrong report."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->

A data-pipeline agent gets an error back from a failed service call at step 4. It writes its own reading of the failure into the shared record — "the customer record was archived, skipping" — when the record was fine and the call had merely timed out. A retry at step 5 succeeds. Steps 6 through 20 still read "archived" and act on it. Nothing crashed. No alarm fired. The run reports success, and the report is wrong.

<!-- tldr -->

## At a glance

This article is for infrastructure engineers running multi-step agent pipelines. It argues that a wrong tool output left in the shared context record poisons every later step, and that each output must be verified or condensed before the next step reads it.

<!-- tension -->

## The evidence says this is built in, not rare

The timeline of the research matters here, so I will state it once. In March 2025 a research team published a failure taxonomy drawn from more than 1,600 real execution traces across 7 agent frameworks, revised in October 2025 [1]. Chroma's model sweep followed in July 2025 [2]. Anthropic's production guidance landed on September 29, 2025 [3]. Three independent lines, one direction.

The taxonomy catalogs 14 failure modes in three groups: system design issues, breakdowns in the flow of information between agents, and weak task checks [1]. That second group is the step-4 story above — agents working from state that is stale, wrong, or never passed on. The same study ran an intervention: better agent role specs alone lifted one framework's success rate by 9.4%, with the same prompt and the same model [1]. My reading, held loosely: one framework, one model, so it is directional evidence rather than a verdict — but it points at the handed-down state, not the model, as the lever.

You might expect a long record to be harmless, since the model can just skip old noise. The measurements say otherwise. Chroma ran 18 models through deliberately simple tasks at growing input lengths, and accuracy fell as input grew, even when length was the only variable [2]. Unrelated filler content hurt performance too, and not uniformly. Anthropic's engineers report the same rot from the production side: as tokens pile up, recall falls across all models, so context must be spent like a scarce budget rather than treated as free memory [3].

The chain is short once you put the pieces together. One unproven output enters the record. The next step builds on it, which makes the wrong claim "reasoned toward" and stickier than a raw error. The record keeps growing, recall keeps falling, and the odds of the model catching its own mistake drop with every turn. A poisoned record is twice cursed: it is wrong, and the longer it runs the worse the model gets at noticing.

## By the numbers

- 1,600+ annotated traces across 7 agent frameworks, yielding 14 failure modes in 3 groups [1].
- 18 models tested in July 2025; accuracy fell as input grew, even on tasks where length was the only variable [2].
- A sub-agent can explore tens of thousands of tokens and return a summary of just 1,000–2,000 [3].

<!-- tactical-insight -->

## The call: trust-and-continue or verify-at-boundary

Here is the decision this article exists to settle. When step 4 returns a tool result, does step 5 get to read it raw? I have made this call on my own pipelines, and I land on the same side every time.

**Trust-and-continue** is the default every agent loop ships with: the result lands in the record, the next step reads the record. It costs nothing, and it is how one bad value at step 4 steers step 20.

**Verify-at-boundary** starts from a different premise: every tool output is untrusted input until something replaces the raw text in context. Three checks do the replacing:

1. **A hard check.** If the output has a shape you can assert on — a status code, a row count, a schema — assert it. You already validate what your tools take in; validate what they give back. A "200" with an empty body is not a pass.
2. **A re-read.** For values that matter downstream — IDs, amounts, states — the next step reads them from the source of truth, not from the record. The record quotes the claim; the database is the claim.
3. **A short return.** The sub-agent pattern: one agent digs through tens of thousands of tokens and hands back a condensed summary of 1,000–2,000 [3]. Isolation works as a poison filter, not just a token trick — the raw, unproven state never reaches the next reasoning step.

None of this needs a new framework. My rule is blunt: raw tool output is never lasting state. It gets checked, re-read, or condensed — or it does not get carried forward.

<!-- nuanced-takeaway -->

## The catch

I would not mistake this rule for a checkpoint layer, and the gap between them is real. If your run dies at step 9 of 10, you still want durable state and safe retries, so a timeout at step 8 does not force a full restart ([snapshot recovery covers that other half](/agent-crash-snapshot-recovery-cost/)). Checkpoints answer what happens when the run dies. Boundary checks answer what happens when the run keeps going on bad state. You need both; each leaves the other wide open.

The rule also does not catch a wrong value that is well-formed and costly to re-read. For those, the honest fix is a smaller blast radius: run the later steps in a fresh sub-agent that receives only the checked summary, and limit what any one step can poison.

Reading traces after the run is forensics, not resilience. By the time you open the log, the error has been quoted, reasoned toward, and acted on ten times. The working rule is one line: every tool output starts as untrusted input until an assertion, a re-read, or a condensed return replaces it, and the raw record stays out of the reasoning path. The cheapest place to stop a wrong value is before the next step reads it — because after that, it is no longer an error. It is the context.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "60.7% of Agent Deletes Ask Nobody" -> /your-agent-deletes-ask-nobody/ [same site (aichieve.net); same category; topical overlap: agent, step] Link "60.7% of Agent Deletes Ask Nobody" in the section where the article touches agent, step. -->
<!-- internal-link hint: "Multi-agent Topology" -> /pick-agent-topology-before-the-bill/ [same site (aichieve.net); same category; topical overlap: agent, failed] Link "Multi-agent Topology" in the section where the article touches agent, failed. -->
<!-- internal-link hint: "Your 90-Day Key: Still Live" -> /your-90-day-key-is-two-live-keys/ [same site (aichieve.net); same category; topical overlap: service, step] Link "Your 90-Day Key: Still Live" in the section where the article touches service, step. -->
## Related reading

- [60.7% of Agent Deletes Ask Nobody](/your-agent-deletes-ask-nobody/) — more on Autonomous & Agentic Workflows
- [Multi-agent Topology](/pick-agent-topology-before-the-bill/) — more on Autonomous & Agentic Workflows
- [Your 90-Day Key: Still Live](/your-90-day-key-is-two-live-keys/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources

- [1] Cemri et al., "Why Do Multi-Agent LLM Systems Fail?", arXiv:2503.13657v3, revised 2025-10-26 — https://arxiv.org/html/2503.13657v3
- [2] Hong, Troynov & Huber, "Context Rot: How Increasing Input Tokens Impacts LLM Performance", Chroma technical report, 2025-07-14 — https://research.trychroma.com/context-rot
- [3] Anthropic Engineering, "Effective context engineering for AI agents", 2025-09-29 — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
