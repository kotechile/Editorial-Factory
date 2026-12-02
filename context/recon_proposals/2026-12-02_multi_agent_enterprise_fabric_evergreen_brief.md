# Evergreen Brief: multi_agent_enterprise_fabric — 2026-12-02
**Archetype:** evergreen
**Vertical:** multi_agent_enterprise_fabric
**Persona:** ai_architect
**Decision the reader is facing:** When an autonomous agent's action reaches a system of record (SAP, Workday, Postgres, a ticketing queue), should the tool call hit it directly, or pass through a deterministic mediation layer — and what must that layer enforce before the write lands?

**Durability:** The mediation pattern is a standing architecture position, not a news event: the figures are dated (DBA-Bench measured in 2026-07 on instrumented PostgreSQL/TiDB; MCP-Universe measured 2025-08; Anthropic's token figures as of Nov 2025), and the pattern's cost/benefit arithmetic — a deterministic gate in front of a stochastic writer — stays true until agents stop being probabilistic. All figures carry an "as of" date.

**De-dup:** Nearest prior artifacts for this vertical: published/2026-10-07_agent-tool-count-ceiling.md (tool-list budget: how many tools one agent holds — not the write-path architecture), published/2026-10-19_your-tool-surface-is-a-release-surface.md (gateway security/release process, agentic_ai vertical), and published/2026-11-26_your-mcp-tax-2x-30x-tokens-per-turn.md (token cost of MCP, not where writes land), and published/2026-10-07_durable-execution-not-a-transaction.md (the state footprint a durable journal plus MCP gateway must carry across a tool boundary — bookkeeping, not the safety case for mediating the write itself). This differs: the thesis is about WHERE the agent's write reaches the system of record and what the mediation layer must enforce (validation, idempotency, audit) — none of those articles argue the anti-corruption layer's safety-and-cost case.

**Thesis:** A stochastic agent must never be the thing that writes to a deterministic system of record: the benchmarks show agents with direct control of production database environments safe-remediate only 17.9% of incidents against 93.4% for a human DBA and that even the best model completes fewer than half of real MCP tool tasks, so the write path must run through a deterministic mediation layer — schema validation, idempotency and audit at the gateway — which is also the pattern that collapses token cost (150,000 → 2,000 tokens in Anthropic's example), making the safe architecture the cheap one.

**Lead:** The vertical's own founder-voice angle #2 ("probabilistic models should never execute raw SQL or write unmediated mutations to systems of record") from context/growth_os/founder-voice.md, seeded by customer-truth.md's ERP double-booking and mainframe-stall anecdotes; anchored with two measured benchmarks found this run.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | DBA-Bench: A Production-Fidelity Benchmark for LLM-Based Database Operations Agents (arXiv 2607.22165v1) | https://arxiv.org/html/2607.22165v1 | 2026-12-02 | Across 848 automated runs on live PostgreSQL/TiDB, best automated Safe Pass is 17.9% vs 93.4% for the human DBA reference (a 75.5-point gap); Safe Pass falls from 19.6% on Easy to 7.6% on Hard scenarios — measured 2026-07 | measured |
| 2 | MCP-Universe: Benchmarking LLMs with Real-World MCP Servers (arXiv 2508.14704) | https://arxiv.org/abs/2508.14704 | 2026-12-02 | On 11 real MCP servers, best model (GPT-5) completes 43.72% of tasks; Grok-4 33.33%, Claude-4.0-Sonnet 29.44% — measured 2025-08 | measured |
| 3 | Anthropic Engineering: Code execution with MCP | https://www.anthropic.com/engineering/code-execution-with-mcp | 2026-12-02 | In Anthropic's example task, moving tool mediation into code drops token usage from 150,000 to 2,000 tokens (a 98.7% saving) — as of Nov 2025 | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The anti-corruption layer: where an agent's write reaches the system of record | 9 | 9 | 8 | 8 | 8.6 | **winner** |
| Durable-execution sagas with compensating transactions for agent writes | 8 | 8 | 6 | 7 | 7.5 | dropped — overlaps the 2026-11-25 replay-contract article and lacks a third fetchable primary anchor |
| Tool-list budget per agent | 8 | 9 | 9 | 8 | 8.5 | dropped — already argued in published/2026-10-07_agent-tool-count-ceiling.md |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=2 decision="sha1:c308b920b4" dedup="matched a prior artifact: 2026-10-07_agent-tool-count-ceilin" window_days=180 checked_at=2026-12-02T18:05:55+00:00 -->
<!-- evergreen-gate:end -->
