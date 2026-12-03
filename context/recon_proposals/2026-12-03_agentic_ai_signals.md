# 30-Day Radar — agentic_ai (2026-12-03)

Window: 2026-11-03 → 2026-12-03. Sources: HN (Algolia), arXiv API. Older signals dropped.

## Raw signals

### S1 — `ext`: agent harnesses get a verifier-proved policy layer (eBPF model)
- URL: https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/ (UT Austin, Yifeng Wang & Aditya Akella, 2026-12-01)
- Angle: distributed microservices architecture / deterministic RPC boundaries
- HN traction: 162 points (2026-12-03)
- Claims (fetched from the page itself, 2026-12-03):
  - Harnesses already fail silently on vendor-baked heuristics: vanilla Claude Code tripped a compaction breaker with 0/204 and 0/150 test outcomes; fixed 80%-threshold compaction "still falls back to standard summarizing compaction at 90% of budget."
  - `ext` lets the agent author execution policies; a Z3 SMT verifier proves each satisfies operator rules before load. In 1,890 policy mutations, the verifier caught every violation fuzzing found **plus 26 fuzzing missed**.
  - Multi-hop research QA full success 33% → 53% at 0.92× run cost; Opus 14/27 → 22/27 solves at the same cost; compaction thrashing eliminated below 75% utilization.
  - RL on the verifier decision as reward: valid policy generation 12.5% → 97.8% (313/320 runs).
- Signal intensity: 92 (primary research, fresh, large measured deltas, direct hit on two vertical angles)

### S2 — Freehand: "the best harness decides the least"
- URL: https://arxiv.org/abs/2612.02442 (Microsoft, 2026-12-01)
- Angle: subagent cost optimization / harness topology
- HN traction: Show HN 2026-12-03
- Claims (fetched from arXiv API abstract, 2026-12-03):
  - Freehand harness = shell + own memory + a meter; all other decisions belong to the model.
  - Outscores every first-party harness (Codex, Claude Code, Gemini CLI) in all 11 settings by 5.1 points average at 49% lower cost; others 17–62% slower in a controlled rerun.
  - Crossover finding: with lower-tier models, first-party harnesses win again — presets are a crutch for weak models, a cage for frontier ones.
- Signal intensity: 90 (primary research, Microsoft, direct quantitative benchmark)

### S3 — Multiagent coding is the future (commentary)
- URL: https://www.kalzumeus.com/2026-11/25/multiagent-coding-is-the-future/ — 82 HN points 2026-11-25.
- Practitioner essay; no measured figures. Kept as context only; not an anchor leg.

## Dropped
- KradleBench, Fleetlayer (Show HN, product posts, <35 pts), Register payment-card agentic attack (security vertical beat), FPGA z86 (off-vertical). All below threshold or off-angle.

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|---|---|---|---|---|
| 1 | `ext`: agent harnesses get a verifier-proved policy layer (eBPF model), UT Austin — 162 HN points 2026-12-03 | https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/ | 2026-12-01 | Vanilla Claude Code tripped a compaction breaker with 0/204 and 0/150 test outcomes; agents author execution policies, a Z3 SMT verifier proves each before load — in 1,890 policy mutations it caught every violation fuzzing found plus 26 fuzzing missed; multi-hop research QA full success 33% → 53% at 0.92× run cost; Opus 14/27 → 22/27 solves at the same cost; RL on the verifier decision lifted valid policy generation 12.5% → 97.8% | distributed microservices architecture / deterministic RPC boundaries | 92 |
| 2 | Freehand (Microsoft): "the best harness decides the least" — shell, own memory, a meter; model decides everything else | https://arxiv.org/abs/2612.02442 | 2026-12-01 | Outscores every first-party harness (Codex, Claude Code, Gemini CLI) in all 11 settings by 5.1 points average at 49% lower cost; others 17–62% slower in a controlled rerun; with lower-tier models the first-party harnesses win again — presets are a crutch for weak models, a cage for frontier ones | subagent cost optimization / harness topology | 90 |
| 3 | Multiagent coding is the future (kalzumeus practitioner essay; 82 HN points) — commentary, no measured figures | https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/ | 2026-11-25 | Practitioner argument that multiagent coding becomes default; kept as context only, not an anchor leg | multi-agent coordination modes | 65 |

## Candidate Synthesis Pairs


<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=3 candidates=0 heuristic=- window=2026-11-03..2026-12-03 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

## Draft synthesis thesis (for the Judge)

**"The fixed middle tier of agent harnesses is dying — simultaneously from above and below."** S2 (Freehand) shows vendor-baked presets (fixed compaction thresholds, prescribed prompts, fixed tool timeouts) lose to a bare shell for frontier models — 5.1 points and 49% cheaper. S1 (`ext`) shows the same fixed heuristics cause measurable failures (0/204 thrashing) and that the replacement isn't vendor code either: agents write their own policies, and a Z3 verifier — not a reviewer — proves them before load (26 violations fuzzing missed; 12.5% → 97.8% valid generation when the verifier is the RL reward). Neither paper could state this alone: one says "decide less," the other says "decide more — but prove it." The emergent thesis is that the harness layer between model and operator is being emptied of unproven human-written heuristics; what remains is a meter, a shell, and a proof. For ai_architect readers this flips harness engineering from prompt-and-threshold tuning to policy verification — an architectural, not operational, change.
