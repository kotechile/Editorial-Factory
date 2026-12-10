# Signals: agentic_ai — 2026-12-10
**Window:** 2026-11-10 → 2026-12-10
**Queries run:** 15 (5 arXiv API relevance sweeps, 5 HN Algolia date-filtered, 5 web)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Tool-Prune: MCP/SDK tool catalogs bloat prompts | https://arxiv.org/abs/2612.12523 | 2026-12-08 | Attaching 60–443+ MCP/SDK schemas inflates prompt length by up to 124k tokens per request; per-query pruning broke provider prefix caching across 1,610 live Claude Code 2.1.325 sessions, multiplying cache-write costs 2×; deferred ToolSearch held 96.2% accuracy at $0.029/task and per-query pruning saves ~7k prompt tokens per request (46%) | tool use and MCP protocol fabric | 88 |
| 2 | Recoverable Context Compression (CB) for long-horizon agents | https://arxiv.org/abs/2612.12493 | 2026-12-08 | Compression-only methods permanently lose original messages; CB stores what it removes under a pointer a single load call resolves, and leads the strongest irrecoverable baseline on all four long-horizon benchmarks (SWE-bench Verified, SWE-bench Pro, TerminalBench 2, BrowseComp-Plus), largest gains on TB2 and BC-Plus | memory tiering topology L1-L4 | 86 |
| 3 | Multi-Granular Tree Memory (MGTM) writes memory at a fraction of the tokens | https://arxiv.org/abs/2612.14626 | 2026-12-09 | Achieves leading LLM-judge scores on LoCoMo, LongMemEval-s and MemEye using at most 22.3% of the write-stage generative tokens of comparably accurate memory baselines | memory tiering topology L1-L4 | 84 |
| 4 | Show HN: Shmem — open-source memory for coding agents, shareable with your team | https://github.com/second-moment-ai/shmem | 2026-12-09 | Team-shareable persistent memory layer for coding agents, decoupled from any single model or harness | memory tiering topology L1-L4 | 72 |
| 5 | Show HN: Ormem — long-term memory for AI agents, 94% on LongMemEval | https://ormem.app/api.html | 2026-12-09 | Independent open-source memory harness reports 94% on LongMemEval, the same benchmark MGTM and commercial baselines are scored on | memory tiering topology L1-L4 | 70 |
| 6 | Finding doom loops in agents' memory in the AI Village | https://aivillageblog.substack.com/p/finding-doom-loops-in-agents-memory | 2026-12-10 | Agents' memory loops observed in the wild: repeated failed retrievals compound instead of correcting, so a badly tiered memory actively degrades the agent | memory tiering topology L1-L4 | 74 |

## Candidate Synthesis Pairs


<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=6 candidates=0 heuristic=- window=2026-11-10..2026-12-10 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

