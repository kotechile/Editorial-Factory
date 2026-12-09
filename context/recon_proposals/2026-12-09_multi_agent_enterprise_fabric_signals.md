# Signals: multi_agent_enterprise_fabric — 2026-12-09
**Window:** 2026-11-09 → 2026-12-09
**Queries run:** 8 (HN Algolia ×6 by keyword; arXiv API ×4 by phrase; web search ×2 date-agnostic fallback; direct fetches ×3 for verification)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Crash-test leaderboard: one approved payment, one process kill, then the framework's documented resume | https://salahmakboul.github.io/call4agents/leaderboard/ | 2026-11-30 | Measured 2026-11-30 (545 run files published): with each framework's documented default resume, every crash run made **2 payments — 140 of 140 runs** across 6 frameworks (LangGraph 1.2.24, Pydantic AI 2.77.0, OpenAI Agents SDK 0.26.0, Google ADK 2.15.1, MS Agent Framework 1.26.0, Claude Agent SDK 0.2.189); every control run paid once (140/140). Rerun 2026-12-01 with the same result on newer releases. | Distributed saga patterns and multi-agent rollbacks | 92 |
| 2 | Practitioner thesis: multiagent coding is a paradigm shift; a hedge-fund runs an internal orchestrator of dozens of coding agents | https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/ | 2026-11-24 | First-party essay (82 pts on HN): "Grimm puts 2–100+ Claudes in a devbox. They can talk to each other." Situational Awareness' internal orchestrator for modern coding tools; author calls multiagent coding "as much of a paradigm shift as LLMs coding"; labs have not yet shipped good products around it. | Distributed saga patterns and multi-agent rollbacks | 85 |
| 3 | Measured: agent orchestration — not the model — is where tool-using agents fail; cost spread is wide | https://arxiv.org/html/2611.41691v1 | 2026-11-30 | University of Michigan + GM study, 6 API-hosted LLM agents on an ultrasonic metal welding pipeline: correctness ranged 39%–100%; in a trace-level audit of 72 attempts, **all 15 failures arose in orchestration** (incomplete cohort coverage, first-listed bias, fabricated tool arguments answered anyway); per-task cost spanned **~16× across models**, input tokens dominating as each turn resends the growing tool-result history. | Compensating transactions for stochastic failures | 88 |
| 4 | "I used to orchestrate agents. Now I orchestrate orchestrators" — the supervision layer is the new unit of work | https://www.nijho.lt/post/orchestrating-orchestrators/ | 2026-11-25 | First-party practitioner post: orchestration itself is being layered — orchestrators of orchestrators — because the coordination surface, not the agent, is what scales. | Model context protocol MCP anti-corruption layer | 70 |
| 5 | Coral: open-source gateway where agents write their own tools | https://github.com/withcoral/coral | 2026-11-16 | Show HN (52 pts, 24 comments): agents author their own tools behind a gateway — pushing the anti-corruption layer from human-maintained glue to agent-maintained surface. | ERP SAP Workday event-driven integration bus | 68 |

**Dating note:** rows 1–3 are event-dated (measured 2026-11-30 for #1; essay dated 2026-11-25 for #2; arXiv published 2026-11-30 for #3). Rows 4–5 are in-window first-party releases. All URLs are in the window and were fetched directly; row 1's figures are counted from its published run files, row 3's from its HTML body and abstract.

## Dated background
- HN Algolia sweep log (queries above), 2026-12-09.
- https://arxiv.org/abs/2612.06883 — "Reasoning on Demand for Production Multi-Agent Assistants" (2026-12-04): continuous vs upfront planning trade-off in a production multi-agent assistant; candidate corroboration, not an anchor.
- https://arxiv.org/abs/2612.00604 — "Benchmarking Continual Learning in Orchestration Agents" (2026-12-01): enterprise agents orchestrate across services different teams own; repeat workflows with different inputs.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=5 candidates=1 heuristic=0.86-0.86 window=2026-11-09..2026-12-09 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

| Pair | Signals | Shared axis | Contrasting axis | Anchor URLs | Heuristic | Flags |
|---|---|---|---|---|---|---|
| 1 | #3 ⨂ #4 | governance_x_runtime | A: Compensating transactions for stochastic failures | B: Model context protocol MCP anti-corruption layer | https://arxiv.org/html/2611.41691v1 https://www.nijho.lt/post/orchestrating-orchestrators/ | 0.86 | prior_cycle_token_overlap:agents |

**Heuristic terms (advisory):**
- #1: token_coverage=0.75 intensity=0.79 angle_fit=1.0 contrast=1.0 → 0.86 (governance_x_runtime)
<!-- synthesis-seed:end -->
