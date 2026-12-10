# Angle Brief — agentic_ai — 2026-12-10 — Synthesis (S1 ⨂ S2+S3)

## Verdict
**Composite 8.4 → PROCEED** (≥ 8.0; beats the best single-signal candidate S1 at 8.0 by ≥ 0.3).
Emergence 9 (0.35) + Dual Authority 8.5 (0.30) + Tension 8 (0.35).

## Collision vector
**The agent's context window is being colonized by its own scaffolding, from two directions at once — tool catalogs from the front, memory pipelines from the back — and the December papers converge on one remedy: never delete what you can point to.**

- Front door (S1, Tool-Prune, arXiv 2612.12523, 2026-12-08): attaching a full MCP/SDK catalog of 60–443+ schemas inflates prompt length by up to 124k tokens per request. Measured across 1,610 live Claude Code 2.1.325 sessions: per-query pruning saves ~7k prompt tokens per request (~46%) but breaks provider prefix caching, multiplying cache-write costs 2×. Deferring tool search (ToolSearch) held 96.2% accuracy at $0.029/task.
- Back door (S2, MGTM, arXiv 2612.14626, 2026-12-09): long-term memory pipelines burn generative tokens just writing memory. MGTM gets leading LLM-judge scores on LoCoMo / LongMemEval-s / MemEye using at most 22.3% of the write-stage tokens of comparably accurate memory baselines — i.e. comparable memory systems spend ~4.5× the tokens to write what it writes.
- The mechanism (S3, Recoverable Context Compression, arXiv 2612.12493, 2026-12-08): both failures are deletion failures. Compression-only context managers permanently lose the originals; CB stores what it removes under a pointer one load call resolves and beats the strongest irrecoverable baseline on all four long-horizon benchmarks (SWE-bench Verified, SWE-bench Pro, TerminalBench 2, BrowseComp-Plus), with the largest gains where observations are ephemeral.

**Neither source states the thesis alone.** S1 prices the tool-catalog tax but treats it as a retrieval problem. S2 prices the memory write tax but treats it as an architecture problem. S3 supplies the shared mechanism: every trick that shrinks context by destroying content (pruning without deferral, compression without recovery, atomized memory extraction) loses on the long horizon, and every mechanism that keeps a pointer (deferred tool search, load-resolvable pointers, tree memory) holds accuracy at a fraction of the tokens. The reader decision follows: audit the agent's context bill by asking one question per shrink — "can I get the original back in one load?"

## De-dup (prior 30 days)
No prior artifact on context-budget colonization or recoverable-vs-irrecoverable compression. Distinct from: "Your MCP Bill Grows 2x–30x Per Server" (2026-11-26 — per-server running bill, not prompt/catalog bloat or prefix-cache interaction), "Your Memory Tier Is Solved: 29 of 199" (2026-11-23 — memory tier selection), 2026-12-07 topology piece. Not a retread.

## Seed-block note
`synthesize_topics.py --seed` returned `rows=6 candidates=0` — mechanical, legitimate (the shared axis is a *resource being contested*, not archetype vocabulary). Scored under §2.5 per the skill's standing instruction; block is fresh (rows=6 matches).

## Reader decision (ai_architect)
Do not prune tool schemas per turn (it breaks prefix caching and costs 2×), do not compress context irrecoverably (it fails TerminalBench-class tasks), do not burn full-rate tokens writing memory. Defer tool selection behind a search interface, keep every eviction under a one-load pointer, and measure memory pipelines on write-stage tokens, not just judge scores.

## Angle Type: Synthesis
Anchors:
1. https://arxiv.org/abs/2612.12523 (2026-12-08)
2. https://arxiv.org/abs/2612.14626 (2026-12-09)
3. https://arxiv.org/abs/2612.12493 (2026-12-08)
