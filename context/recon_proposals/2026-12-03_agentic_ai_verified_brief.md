# Verified Brief: agentic_ai — 2026-12-03 (Synthesis S1 ⨂ S2)

| # | Signal Leg | Claim | Status | Source URL | Verbatim |
|---|------------|-------|--------|-----------|----------|
| 1 | A (Freehand) | Freehand outscores every first-party harness in all 11 settings | VERIFIED | https://arxiv.org/abs/2612.02442 (API fetch 2026-12-03) | "Freehand is better, cheaper, and faster at the same time. It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 49% lower cost" |
| 2 | A | Other harnesses run 17–62% longer | VERIFIED | same | "each of the other harnesses takes 17-62% longer" |
| 3 | A | Crossover: lower-tier models favor first-party presets | VERIFIED | same | "while with lower-tier models the first-party harnesses win again" |
| 4 | B (ext) | Fixed harness heuristics cause measurable failures: 0/204 and 0/150 outcomes | VERIFIED | https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/ (page fetch 2026-12-03) | "6 aborted both runs due to compaction thrashing ( 0/204 both times ), tripping the breaker after just 10 model requests"; "compacted six times in 22 tool calls before hitting the breaker ( 0/150 tests passed)" |
| 5 | B | Z3 verifier proves every policy before load; caught all fuzzing violations + 26 more | VERIFIED | same | "an SMT verifier (Z3) proves that it satisfies the built-in and operator-specified rules for every valid hook input"; "the verifier caught every violation fuzzing found plus 26 more that fuzzing missed" |
| 6 | B | RL on verifier decision: valid policy generation 12.5% → 97.8% | VERIFIED | same | "Using the verifier's acceptance decision as an RL reward increased valid policy generation from 12. 5% to 97. 8%" |
| 7 | B | Research QA full success 33% → 53% at 0.92× run cost | VERIFIED | same | "ext improved multi-hop research QA full success from 33% to 53% at the same end-to-end cost (0. 92× excluding policy authoring)" |
| 8 | B | Opus 14/27 → 22/27 solves at same cost | VERIFIED | same | "Opus from 14/27 to 22/27 solves at the same cost" |
| 9 | Bridge | Both published 2026-12-01 — the same day, opposite prescriptions | VERIFIED | both URLs | arXiv `published` 2026-12-01; UT page "Published December 1, 2026" |

Removed/flagged: the 0.85× thrashing-cost figure is quoted in context as the added cost of thrashing ("up to 0.85×" incremental) — do not generalize; thrash elimination claim pinned to "no policy-driven thrashing below 75%" utilization. Microsoft Freehand repo: https://github.com/microsoft/FreeHand (do not cite figures from the README; the abstract is the record).

Drafter rules: quote the table/page verbatim above; 0/204 is Claude Code vanilla harness; 33%→53% is full success on multi-hop research QA, not accuracy (accuracy 75%→87%).
