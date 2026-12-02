# Signals: agentic_resilience_failure — 2026-12-02
**Window:** 2026-11-02 → 2026-12-02
**Queries run:** 8 (HN Algolia dated ×4: agent failure / agent error recovery / agent rollback / agent reliability; web_search arXiv taxonomy sweep ×2; publisher-date probes ×2; arXiv API returned 403 (WAF) — taxonomy legs carried via search-backend hits, see Dating note)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Basis×AWS formally verified S3 compensator ("undo button" for agents) | https://www.basis.ai/blog/undo-for-agents/ | 2026-11-17 | Synthesized compensators give agent API calls transactional semantics: verified-with-opportunities variant completed-and-restored 13 of 31 tasks (up from 1) with zero errors/state mismatches across 1,860 task evaluations; unverified counterexample-only synthesis had 43 errors and one mismatch on the same evaluations. Compensator refuses any call it cannot undo. | state recovery and checkpointing / transactional undo | 85 |
| 2 | "No Free Lunch, No Free Rollback" — reversibility as the split that sets how much engineer input an agent needs | https://dorcohen.dev/posts/no-free-lunch-no-free-rollback/ | 2026-11-15 | In 20,574 real coding-agent sessions, 90.5% of problems developers pushed back on cost effort and trust, not irreversible damage, and 91.5% of resolved ones still needed the developer to correct the agent; Claude Code users accept 93% of permission prompts; on one leaderboard two models both answering wrong picked the same wrong answer 60% of the time; short-issue agents that ask questions resolve 69.4% vs 54.8% without. | compound reliability math / cascading error containment | 80 |
| 3 | Suncly MCP Reliability Index — agents cannot verify what a tool will do before acting | https://fomo.observer/suncly-launches-ai-agent-reliability-index-with-cloudflare-topping-blind-spot-list/ | 2026-11-26 | Of 432 company MCP servers in the official registry, 74% would not answer "what can an agent do?" without a login (incl. Stripe, PayPal, Notion, GitLab, Figma); of the 25 best-known responders, 18 leave agents to guess at least one input; Cloudflare's server topped the list at a 100% missing-description rate across 407 context tokens; Fiverr 30.4%, Paytm 27.2%; only 3 of 22 large-site agent servers are both open and fully explained. | agentic failure mode taxonomy / error containment | 75 |
| 4 | Rollikey — deterministic rollback and 60-second airlock released as a public repository under the paper of record's own name | https://github.com/rollikey/rollikey | 2026-11-30 | Ships per-action deterministic rollback plus a 60-second airlock delay for MCP tool calls — a shippable instance of the compensator pattern for arbitrary agents rather than a lab prototype. | transactional undo redo rollbacks | 65 |

**Dating note:** Rows 1–3 are dated from the publisher's own date field (basis.ai `article:published_time` = 2026-11-17; dorcohen.dev `<time datetime="2026-11-15">`; fomo.observer release dated Tuesday of Slush week, published 2026-11-26). Row 4 is dated from the HN submission (`hn.algolia.com` created_at 2026-11-30) and is a code row kept out of pairing vocabulary. arXiv's export API is blocked (403) from this host this run; no in-window arXiv paper could be dated or quoted from its own page, so no arXiv row is admitted — the taxonomy background below carries them instead.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=4 candidates=0 heuristic=- window=2026-11-02..2026-12-02 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

## Dated background
- MAST taxonomy (Why Do Multi-Agent LLM Systems Fail?, arXiv:2503.13657): 14 failure modes, 3 categories; failure rates 41.4% (ChatDev) to 86.7% (OpenManus) across seven frameworks. Published 2025 — out of window; background for the taxonomy angle. https://arxiv.org/abs/2503.13657
- "Beyond the Leaderboard" cross-cutting failure synthesis (six failure clusters incl. long-horizon degradation from context accumulation), arXiv 2607.05775, first submitted 2026-07-07 — out of window. https://arxiv.org/abs/2607.05775
- MCP reliability index data repository (Suncly-Tech): https://github.com/Suncly-Tech/mcp-reliability-index
