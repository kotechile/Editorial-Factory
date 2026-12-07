# Verified Brief — agentic_ai — 2026-12-07 — Synthesis (S1 ⨂ S2)

Composite 9.0 → PROCEED. Both anchor legs fetched from their primary pages on 2026-12-07; every load-bearing figure below is quoted from fetched text (dual-anchor gate §5 satisfied — each leg verified on its own host).

## Anchor 1 — Hatchery, "The bitter lesson for agent memory" (2026-12-02, 630 HN points 2026-12-06)
- Source URL: https://hatchery.build/blog/the-bitter-lesson-for-agent-memory — fetched 2026-12-07 (full text cached in scratch; figures verbatim from the page).
- Verified claims:
  - "Allowing an agent to run SQL queries and search over its own event log beats or matches specialised memory systems in all major memory benchmarks and scales with model intelligence."
  - DolphinBench (600 tasks, GPT-5.6 Luna high effort): Raw logs (Tardigrade) 85.7% · $4.73; Graphon V1 84.0% · $11.84; Supermemory 83.0% · $71.18; Mem0 70.7% · $96.21; Hindsight 69.5% · $84.65; Honcho 68.5% · $142.85; Built-in 65.7% · $61.48.
  - Model scaling on DolphinBench: GPT-6 Luna 87.2% · $2.47 → GPT-6.1 Terra 90.5% · $20.32 → GPT-6.1 Sol 93.8% · $36.38; bare ICL 500K same tiers 74.0% · $23.66 → 91.7% · $309.15.
  - History-size scaling (raw logs, GPT-6.1 Sol − GPT-6 Luna): BEAM-100K +6.4 pts, BEAM-500K +4.9, BEAM-1M +9.9, BEAM-10M +13.8 (53.2%→67.0%); LongMemEval V1-S +8.8 (85.8→94.6), V1-M +10.8 (81.4→92.2).
  - Sleep-time consolidation: "raw logs alone roughly double the stateless baseline… 0.422 to 0.768 on Opus 5.5, 0.282 to 0.727 on GPT-6.1 Terra"; consolidation gains only on small/mid tiers.
  - Caveat to carry: self-reported leaderboards (Graphon, Supermemory noted by the source itself); benchmark names are the essay's own (DolphinBench, BEAM) — attribute to Hatchery, not as industry standards.

## Anchor 2 — Google Cloud, "What's new in AI infrastructure this month" (published 2026-11-30)
- Source URL: https://cloud.google.com/blog/topics/ai-infrastructure/whats-new-in-ai-infrastructure-this-month — fetched 2026-12-07; page date `November 30, 2026` confirmed in fetched HTML.
- Verified claims (verbatim from the page):
  - "Ahead of KubeCon + CloudNativeCon North America, Agent Substrate, gVisor, and OpenRL were accepted into the CNCF Sandbox, while Agent Substrate reached 1.0 and became generally available on GKE."
  - "Agent Substrate decouples stateful agent sessions from active compute, restoring snapshotted idle sessions onto warm worker pools in under 500 milliseconds at up to 10x the density of standard containers."
  - "New Cloud Run instances are dedicated, singleton compute runtimes on Cloud Run that won't shut down when the agent is idle… the cost to run a Cloud Run instance with 1 vCPU and 1 GiB of memory continuously for 30 days is just $5.70."

## Supporting legs (verified from arXiv API abstracts, 2026-12-07)
- DC-Bench, arXiv 2612.01503 (2026-12-01): 800 trajectory pairs, 8 domains; decision-critical = "changing its value changes the correct next action"; existing memory benchmarks "do not systematically check" decision use; L1 recoverability vs L2 decision use.
- LongMemOS, arXiv 2612.04831 (2026-12-03): write-time LLM/embedding calls add "per-turn inference costs, endpoint coupling, and provenance loss"; replacement is append-only, sequence-numbered, SHA-256-verified store with supersedes chains.

## Persona decision (ai_architect)
Kill the bought memory tier. Own the append-only event log, serve recall with agentic search at query time, and hold session state in runtime substrate (snapshot/restore ≤500 ms) — not in a memory vendor's store. De-dup: no prior artifact on this thesis (last winners: harness decision-rights 2026-12-03; billing pieces 2026-11-26).

## Angle Type: Synthesis
Anchors:
1. https://hatchery.build/blog/the-bitter-lesson-for-agent-memory (2026-12-02)
2. https://cloud.google.com/blog/topics/ai-infrastructure/whats-new-in-ai-infrastructure-this-month (2026-11-30)
