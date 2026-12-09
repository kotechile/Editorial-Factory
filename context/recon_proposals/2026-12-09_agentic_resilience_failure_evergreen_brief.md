# Evergreen Brief: agentic_resilience_failure — 2026-12-09

**Archetype:** evergreen
**kind:** evergreen | **evergreen:** true
**Vertical:** agentic_resilience_failure
**Persona:** infra_engineer

**Working title (draft):** "The Error That Outlives Its Step"

**Decision the reader is facing:** When an agent's mid-chain tool output is wrong — or merely unverified — does the next step get to condition on it? The infra_engineer is choosing between trust-and-continue (let the transcript carry every intermediate result forward) and verify-at-boundary (treat each tool output as untrusted input until a deterministic check, re-derivation, or condensed sub-agent return replaces the raw text in context). The call: raw tool outputs are untrusted inputs — each one is verified or compacted at the boundary before the next step reads it, because the transcript is the only state the failure needs to survive.

**Durability:** Context poisoning is structural, not a model-version artifact: any autoregressive agent loop that appends its own outputs to context inherits it, and every figure below is a dated snapshot — the the failure taxonomy trace study **as of** arXiv:2503.13657v3 (retrieved 2026-12-09), the context-rot sweep **as of** Chroma's technical report (July 2025, retrieved 2026-12-09), and Anthropic's context-engineering guidance **as of** its Sep 29, 2025 engineering post (retrieved 2026-12-09). What expires is which vendor ships a "context quarantine" button; the rule "an unverified intermediate output is the failure, and the next step is the blast radius" does not.

**Thesis:** The most expensive agent failures are not crashes — they are wrong values that the transcript keeps quoting back to the model. A single bad tool output or faulty intermediate conclusion sits in the context window and every later step reads it as established; nothing raises an exception because nothing technically malfunctioned. Two measured anchors say this class is large and the fix is architectural, not prompt-hygiene: the the failure taxonomy study of 1,600+ annotated multi-agent traces across 7 frameworks finds 14 distinct failure modes clustered into three categories, with inter-agent misalignment — agents working from inconsistent or never-passed context — one of the three, and a single intervention study showing that fixing agent role specification alone lifted ChatDev's success rate by +9.4% with the same prompt and LLM. Chroma's 18-model sweep shows why the damage compounds: model performance grows increasingly unreliable as input length grows — even on deliberately simple tasks — and distractor content degrades performance with non-uniform impact, so a poisoned transcript is both wrong *and* harder to reason over the longer it runs. Anthropic's engineering guidance converges on the boundary discipline: context is a finite attention budget with diminishing returns, and the sub-agent pattern works precisely because a sub-agent can explore tens of thousands of tokens but returns only a condensed, distilled summary — often 1,000–2,000 tokens — so the raw, unverified intermediate state never reaches the next reasoning step. Checkpointing (covered elsewhere on this desk) protects against the run *dying*; boundary verification protects against the run *living on with the wrong value*.

**Lead:** From the vertical's own `primary_angles` in `context/verticals.json` ("context poisoning mitigation", "agentic failure mode taxonomy") read against the persona's `wants` for `infra_engineer` in `context/personas.json`, and against `context/growth_os/founder-voice.md` §3 for this vertical, whose failure taxonomy names Context Poisoning — "an erroneous intermediate tool output contaminating all subsequent reasoning steps" — as its own bucket, distinct from Instruction Drift, Tool Hallucination, and Cascading Error Loops. `context/growth_os/customer-truth.md` supplies the field shape: the compound-failure anecdote where a 95%-per-step chain stalls at 59.8% end-to-end, and the invoice agent whose in-memory state restarted after a Step-8 Stripe 504 and double-booked $18,000 — both show later steps conditioning on state that should have been gated. GSC was not re-run for this brief (bonus signal only on a young site; low volume never vetoes a durable topic). NOT a news sweep: no 30-day window, no virality Judge.

**Sources (Pre-Flight Data Gate):**

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Cemri et al., "Why Do Multi-Agent LLM Systems Fail?" (arXiv:2503.13657v3) | https://arxiv.org/html/2503.13657v3 | 2026-12-09 | 1,600+ annotated execution traces across 7 popular MAS frameworks; the 14-mode failure taxonomy identifies 14 unique failure modes clustered into 3 categories (system design issues, inter-agent misalignment, task verification); inter-agent misalignment = "a breakdown in critical information flow from inter-agent interaction and coordination during execution"; intervention study: improving agent role specifications alone yields a +9.4% success rate increase for ChatDev with the same user prompt and LLM (GPT-4o) | measured |
| 2 | Hong, Troynov & Huber, "Context Rot: How Increasing Input Tokens Impacts LLM Performance" (Chroma technical report, July 2025) | https://research.trychroma.com/context-rot | 2026-12-09 | Evaluates 18 LLMs; performance grows increasingly unreliable as input length grows, even on intentionally simple tasks; distractors degrade model performance and have non-uniform impact | measured |
| 3 | Anthropic Engineering, "Effective context engineering for AI agents" (Sep 29, 2025) | https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents | 2026-12-09 | Context rot: as token count grows, the model's ability to accurately recall information decreases, across all models; context is a finite "attention budget" with diminishing marginal returns; sub-agent architectures return a condensed, distilled summary — often 1,000–2,000 tokens — after exploring tens of thousands of tokens, isolating raw search context from the lead agent | vendor (informed by internal systems) |

**De-dup:** Nearest prior artifacts: `published/` 2026-12-09 "Snapshots Cut Agent Crash Costs 25%" (this vertical) is about durable-execution checkpoints and crash *restarts* — the failure there is a run dying and redoing work; this piece is the run *surviving with a wrong fact* — no exception, no restart, just contaminated downstream conditioning. 2026-11-25 "91% Precision, 66 Days Late: Agent Failures Nobody Sees" is about detection latency, and 2026-11-18 "Your Transcript Says Done: Success Fails at 28%" is about premature success signaling — neither argues the verify-at-boundary pattern for intermediate tool outputs. Cross-vertical check: grep for prior artifacts arguing boundary verification / context quarantine found none.

**Candidate topics considered:**

| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Context poisoning: verify-at-boundary for intermediate tool outputs | 9 | 9 | 3 verified sources, 3 hosts | 9 | 9.0 | proceed |
| Compound reliability math 0.95^10 | 8 | 8 | field anecdote only (customer-truth) | 8 | 7.9 | drop — no fetchable primary source with the figure |
| State recovery / checkpointing deep-dive | 8 | 8 | overlaps the 2026-12-09 published artifact | 8 | 7.8 | drop — de-dup |

**Title guard:** must not repeat: "Snapshots Cut Agent Crash Costs 25%" (2026-12-09), "91% Precision, 66 Days Late: Agent Failures Nobody Sees" (2026-11-25), "Your Transcript Says Done: Success Fails at 28%" (2026-11-18).

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:e2853e493d" dedup="matched a prior artifact: 2026-12-09" window_days=180 checked_at=2026-12-09T17:38:55+00:00 -->
<!-- evergreen-gate:end -->
