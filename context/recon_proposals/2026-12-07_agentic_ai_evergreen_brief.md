# Evergreen Brief: agentic_ai — 2026-12-07
**Archetype:** evergreen
**Vertical:** agentic_ai
**Persona:** ai_architect
**Decision the reader is facing:** An architect sizing an agentic runtime this quarter must decide, per workload, between a single-threaded linear agent, an orchestrator-worker fan-out, and a peer multi-agent topology — and the wrong choice silently burns 4–15× the tokens while raising failure rates, so the decision needs a numeric rule now, at design time, not after the first bill.
**Durability:** The trade-off between context sharing and parallel capacity is structural to LLM systems, not a vendor feature cycle: measured token multipliers (4×/15×), the failure-rate band for multi-agent frameworks, and the verified +15.6%/+9.4% intervention gains are architectural constants, as of 2026-12-07 fetched from sources last revised 2025-10-26 (MAST v3) and 2025 (Anthropic engineering post); the article states each figure with its as-of source date, and a topology-selection rule keyed to task parallelizability stays true across model generations.
**De-dup:** The nearest prior artifacts are "Your Agent Fan-Out Bills 3.8×: 16 Agents, One Price Tag" (2026-11-26 — cost accounting of a fan-out bill) and "Exactly-Once Is Not the Model's Job" (2026-12-03 — delivery semantics, not topology). This article is a design-time topology decision framework (when orchestrator-worker beats single-thread, when the Cognition context-sharing principles forbid fan-out, and the measured failure modes of the wrong choice) — no prior artifact in the last 180 days of this vertical decides the topology.
**Thesis:** The topology decision is a measured trade between context sharing and parallel token capacity: fan out only work that is truly parallelizable and verification-gated, keep one thread of decisions everywhere else, because the measurements put the wrong choice at 15× token burn and up to 86.7% framework failure rates.

**Lead:** The vertical's own `multi-agent coordination modes` angle (context/verticals.json), crossed with the ai_architect persona's stated want for "state recovery patterns, microservice RPC boundaries" — anchored in Anthropic's own multi-agent engineering post and the MAST failure taxonomy (arXiv 2503.13657, v3 revised 2025-10-26).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Anthropic Engineering — How we built our multi-agent research system | https://www.anthropic.com/engineering/built-multi-agent-research-system | 2026-12-07 | 90.2%: a multi-agent system (Opus 4 lead, Sonnet 4 subagents) outperformed single-agent Opus 4 by 90.2% on Anthropic's internal research eval | measured |
| 2 | Anthropic Engineering — same post | https://www.anthropic.com/engineering/built-multi-agent-research-system | 2026-12-07 | Agents use about 4× more tokens than chat; multi-agent systems about 15× more than chats | measured |
| 3 | Anthropic Engineering — same post | https://www.anthropic.com/engineering/built-multi-agent-research-system | 2026-12-07 | Token usage alone explains 80% of the performance variance on BrowseComp; three factors explain 95% | measured |
| 4 | Anthropic Engineering — same post | https://www.anthropic.com/engineering/built-multi-agent-research-system | 2026-12-07 | Effort-scaling rules: simple fact-finding = 1 agent with 3–10 tool calls; comparisons = 2–4 subagents with 10–15 calls each; complex research = more than 10 subagents | measured |
| 5 | MAST: Why Do Multi-Agent LLM Systems Fail? (arXiv 2503.13657v3) | https://arxiv.org/html/2503.13657v3 | 2026-12-07 | 41% to 86.7% failure rate measured across 7 state-of-the-art open-source multi-agent frameworks | measured |
| 6 | MAST — same paper | https://arxiv.org/html/2503.13657v3 | 2026-12-07 | Adding a high-level task-objective verification step to ChatDev yielded a +15.6% improvement in task success on ProgramDev | measured |
| 7 | MAST — same paper | https://arxiv.org/html/2503.13657v3 | 2026-12-07 | Improving agent role specifications alone yielded a +9.4% success-rate increase for ChatDev with the same prompt and model (GPT-4o) | measured |
| 8 | MAST abstract (arXiv 2503.13657) | https://arxiv.org/abs/2503.13657 | 2026-12-07 | Failure taxonomy built from 150 expert-annotated traces at inter-annotator agreement kappa = 0.88; 14 failure modes in 3 categories; 1600+ annotated traces across 7 frameworks | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Multi-agent coordination topology: when to fan out, when to stay single-threaded (decision framework from measured token multipliers + failure taxonomy) | 9 | 9 | 9 | 8 | 8.8 | **winner** |
| MCP contract fabric for agentic runtimes | 7 | 8 | 5 | 7 | 6.8 | dropped — overlaps the published "Your MCP Bill Grows 2x–30x Per Server" (2026-11-26) and the anchors would lean vendor |
| Distributed microservices RPC boundaries for agent tool calls | 7 | 8 | 6 | 6 | 7.0 | dropped — nearest anchors are conceptual, not measured on agentic runtimes |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=8 fetched=8 sources=3 hosts=2 decision="sha1:5f0dce16c9" dedup="matched a prior artifact: 2026-11-26" window_days=180 checked_at=2026-12-07T17:32:37+00:00 -->
<!-- evergreen-gate:end -->
