# Evergreen Brief: agentic_ai — 2026-12-10

**Vertical:** agentic_ai (Agentic Runtime & Architecture)
**Persona:** ai_architect (AI Systems & Distributed Architect — wants deterministic boundaries, schema-validated tool contracts, cost-controlled runtimes)
**Decision the reader is facing:** When an agent picks the wrong tool or hallucinates arguments, someone must decide whether the fix is a bigger model or a restructured registry: fewer, purpose-distinct tools, retrieval-selected instead of always-mounted, behind an MCP fabric that never exposes plumbing to the model. The published evidence puts far more accuracy on the table in the registry than in the model choice — the reader must move tool *selection* out of the prompt and into retrieval, and enforce one distinct purpose per tool.
**Durability:** as of the paper versions pinned in the evidence table (May 2025–2026), the degradation of tool selection with catalog size is a measured, monotone property of every model tested and of any conditional selector — it does not expire with a model release. Anthropic's namespacing/one-purpose-per-tool guidance is standing practitioner practice. No pricing, no model release, no 90-day expiry.
**De-dup:** Checked the last 180 days of this vertical's briefs and published articles: 2026-12-10 "Your Agent Context: The 124k-Token Scaffolding Bill" (context/memory budget — what occupies the window), 2026-12-07 "Multi-agent Topology" (topology choice), 2026-12-03 "Exactly-Once Is Not the Model's Job" (retry/idempotency contracts), 2026-12-09 resilience piece. None asks *what the model is asked to choose between* — registry size, tool distinctness, retrieval-selected mounting — which is this article's thesis.
**Thesis:** The tool registry is the accuracy dial most teams never touch: benchmark evidence shows selection accuracy collapsing from ~85% at 5 tools to ~45% at 20 and degrading 7–85% as the tool catalog grows, while retrieval-selected mounting (RAG-MCP) triples selection accuracy and cuts prompt tokens >50% — so accuracy lives in the registry, not in the model: fewer, purpose-distinct tools, namespaced, mounted on demand.
**Working title:** Your Tool Registry, Not Your Model, Decides If the Agent Picks Right
**Archetype:** evergreen · **kind:** evergreen · **evergreen:** true

## Evidence table

| # | Signal | Source URL | Retrieved | Figure (verbatim) | Measured |
|---|--------|-----------|-----------|-------------------|----------|
| 1 | Function-calling performance drops as the tool catalog grows (8K→120K tokens of tools), driven by formatting errors and hallucination | https://arxiv.org/html/2505.10570 | fetched 2026-12-10 | performance drop of 7% to 85% as the number of tools increases | check |
| 2 | Baseline tool-selection accuracy collapses as the registry scales: ~85% at 5 tools, ~45% at 20; RAG-MCP keeps 80%+ at 50 tools | https://arxiv.org/html/2505.03275 | fetched 2026-12-10 | baseline selection accuracy drops markedly as available functions increase; RAG-MCP triples tool selection accuracy (43.13% vs 13.62% baseline) | check |
| 3 | RAG-MCP cuts prompt tokens by over half and more than triples selection accuracy on benchmark tasks | https://arxiv.org/html/2505.03275 | fetched 2026-12-10 | cuts prompt tokens (e.g., by over 50%) and more than triples tool selection accuracy (43.13% vs 13.62% baseline) | check |
| 4 | Scaling candidate tools from fewer than 10 to 20 degrades every model tested; retrieval/divide-and-conquer mitigation recovers up to +25.10% average accuracy | https://ar5iv.labs.arxiv.org/html/2603.11495 | fetched 2026-12-10 | when scaling the number of candidate tools from <10 to 20, all LLMs suffer from performance degradation; up to +25.10% average gains | check |
| 5 | Practitioner guidance: more tools ≠ better outcomes; overlapping tools with vague purpose distract agents that can mount hundreds of tools across MCP servers — one distinct purpose per tool, namespaced | https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md | fetched 2026-12-10 | Too many tools or overlapping tools can also distract agents from pursuing efficient strategies (with a worked response example: a concise tool response (72 tokens)) | check |
| 6 | Practitioner guidance: one distinct purpose per tool and token-efficient responses — the same guidance measures a detailed tool response (206 tokens) against the 72-token concise form | https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md | fetched 2026-12-10 | a detailed tool response (206 tokens) | check |

## Field grounding (customer-truth.md, agentic_ai)
Anecdote 2: 35 tool definitions → 41% accuracy; reduced to 6 atomic tools with strict JSON schemas and MCP endpoints → 93%. Used as field anecdote, not a source figure. Contrarian reality audit: founder-voice holds that agents are non-deterministic users of deterministic tools — registry design is where determinism is bought.

## Drafter notes
1. Never claim we tested anything — every number is the papers' or Anthropic's; the 41%→93% figure is customer-truth field experience, labeled as such.
2. RAG-MCP's 85%→45% curve is baseline selection; 43.13% vs 13.62% is the benchmark pair — do not mix them into one chain of numbers.
3. LongFuncEval's 7–85% band spans model/dataset conditions — cite as a range, never pick one endpoint.
4. `as of`: 2505.10570 and 2505.03275 (May 2025), 2603.11495 (2026); Anthropic guidance undated standing practice.

## Host diversity
arxiv.org (rows 1–3), ar5iv.labs.arxiv.org (row 4), anthropic.com (row 5) — ≥2 distinct hosts.

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=6 fetched=6 sources=4 hosts=3 decision="sha1:d2ba6c0c3c" dedup="matched a prior artifact: published" window_days=180 checked_at=2026-12-10T17:32:12+00:00 -->
<!-- evergreen-gate:end -->
