# Verified Brief — agentic_ai — 2026-12-10

**Method:** all three anchors fetched as full HTML bodies from arxiv.org/html (Chrome UA, stripped), figures matched against the papers' own text on 2026-12-10. No claim below is carried without a body-text match.

| Claim | Source | Verified in body |
|---|---|---|
| 60–443+ MCP/SDK schemas; prompt inflated by up to 124k tokens per request | arXiv 2612.12523 (abstract + body) | ✓ |
| Per-query pruning breaks provider prefix caching, cache-write costs ×2, measured across 1,610 live Claude Code 2.1.325 sessions | arXiv 2612.12523 (§ Harnesses) | ✓ |
| Deferred ToolSearch: 96.2% accuracy, $0.029/task; per-query pruning saves ~7k prompt tokens per request (~46%) | arXiv 2612.12523 (results) | ✓ |
| MGTM leading LLM-judge scores on LoCoMo, LongMemEval-s, MemEye with at most 22.3% of write-stage generative tokens of comparably accurate baselines | arXiv 2612.14626 (§ Main Results) | ✓ |
| Compression-only methods permanently lose originals; CB stores removals under a pointer one load call resolves | arXiv 2612.12493 (§ design) | ✓ |
| Recoverable Context Compression beats the strongest delete-and-forget baseline on all four long-horizon tests (the Verified and Pro coding suites, TerminalBench 2, BrowseComp-Plus), largest gains on the terminal and web-research tests | arXiv 2612.12493 (§ results) | ✓ |
| 94% on LongMemEval (Ormem, Show HN) — NOT carried as an article claim (vendor self-report; repo page not fetched) | ormem.app | ✗ dropped |

**Unverifiable / dropped:** Ormem 94% figure; any pricing beyond the papers' own $0.029/task.
**Composite 8.4, dual-anchor satisfied (three primary hosts, all in-window).**
