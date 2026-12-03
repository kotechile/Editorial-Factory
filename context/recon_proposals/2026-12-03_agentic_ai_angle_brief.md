# Angle Brief — agentic_ai — 2026-12-03 — Synthesis (S1 ⨂ S2)

## Verdict
**Composite 9.0 → PROCEED** (≥ 8.0, and beats the best single-signal candidate 8.7 by ≥ 0.3).
Precedence rule satisfied: Emergence 9 (0.35) + Dual Authority 9 (0.30) + Tension 9 (0.35).

## Collision vector
**The fixed middle tier of agent harnesses is being emptied — simultaneously from above and below.**
- From above (S2, Freehand, Microsoft, arXiv 2612.02442, 2026-12-01): vendor-baked presets — prescribed prompts, fixed tool timeouts, threshold compaction — lose to a bare shell + own memory + a meter for frontier models: outscores Codex, Claude Code and Gemini CLI in all 11 settings, 5.1 points average at 49% lower cost, and every other harness 17–62% slower. With lower-tier models the presets win again: a crutch for weak models, a cage for frontier ones.
- From below (S1, `ext`, UT Austin, 2026-12-01, 162 HN points): the same fixed heuristics measurably fail — vanilla Claude Code tripped a compaction breaker with 0/204 and 0/150 outcomes, 0.85× run cost on thrashing. The replacement is not vendor code either: the agent authors its own execution policies and a Z3 SMT verifier proves each one before it loads — 1,890 policy mutations, the verifier caught every violation fuzzing found plus 26 fuzzing missed; RL on the verifier's decision as reward lifted valid policy generation from 12.5% to 97.8%; research QA full success 33% → 53% at 0.92× cost; Opus 14/27 → 22/27 solves at the same cost.

**Neither source states the thesis alone.** Freehand says "decide less"; `ext` says "decide more — but prove it." Together: the harness layer between model and operator is losing every human-written heuristic, and what remains is a meter, a shell, and a proof. Harness engineering stops being prompt-and-threshold tuning and becomes policy verification.

## De-dup (prior 30 days)
No prior artifact on harness decision-making. Recent winners (2026-11-26 fan-out bills 3.8×, MCP per-server bill 2x–30x, memory tiering 29-vs-199) are cost/accounting and memory-topology theses. This is a new thesis for the vertical. Not a retread.

## Seed-block note
`synthesize_topics.py --seed` returned `rows=3 candidates=0` — mechanical, legitimate (no archetype tokens shared; the shared axis is harness decision-rights, not vocabulary). Scored under §2.5 per the skill's standing instruction; block is fresh.

## Reader decision (ai_architect)
Stop hand-tuning compaction thresholds, timeout tables and prescriptive prompts. Either grant the model full latitude (Freehand: meter + shell + memory) or accept agent-authored policies — only behind a formal verifier. Carrying either into production changes the harness maintenance budget, not just task scores.

## Angle Type: Synthesis
Anchors:
1. https://arxiv.org/abs/2612.02442 (2026-12-01)
2. https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/ (2026-12-01)
