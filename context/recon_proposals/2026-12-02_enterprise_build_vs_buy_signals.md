# Signals: enterprise_build_vs_buy — 2026-12-02

**Window:** 2026-11-02 → 2026-12-02
**Queries run:** 14 (HN Algolia ×7, web_search ×6, direct primary-source fetches ×5)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Revolut makes self-hosted GLM the default coding model, frontier models "the exception" | https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345 | 2026-11-03 | 56 Nvidia B200 GPUs serve GLM-5.3 to roughly 2,000 engineers at $0.30 per million input/output tokens — about one-tenth of what the company spent on OpenAI Codex / Anthropic Claude Code; 60% coding-time and 70% lead-time improvement after rollout (Abitbol, AI Engineer NYC, figures are Revolut's own) | self-hosted infrastructure vs managed cloud services TCO | 88 |
| 2 | Notion discloses Fireworks AI third-party vendor incident; customers' chat transcripts exposed | https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor | 2026-12-02 (observation; events 2026-11-03/04) | Notion disconnected its systems from Fireworks on 2026-11-03 and all data was deleted from Fireworks' systems on 2026-11-04; affected transcripts included the full text of users' chat messages, including names, email addresses and API tokens; the Insights feature has been disabled and open-weight inference via Fireworks stopped; investigation ongoing | api ingestion and third-party service redundancy costs and fallback layers | 84 |
| 3 | A solo engineer runs a fully self-hosted, agentic software development factory on home hardware | https://kudmitry.com/articles/self-hosted-software-development-factory/ | 2026-11-29 | One MacBook-plus-home-machine setup runs "an army of LLM agents" 24/7 behind a VPN, replacing cloud-hosted dev-tool subscriptions with owned hardware (331 points on Hacker News 2026-11-29) | internal tooling maintenance tax calculator with loaded salary rates | 72 |

**Dating note:** Row 1 and row 3 are first-party/press pages dated in-window. Row 2 is a live status page dated by observation (2026-12-02) with the event dates (2026-11-03 disconnect, 2026-11-04 deletion) stated inside the claim cell.

## Dated background
- McKinsey State of AI 2026 (published 2026-08-25): 32% of 1,719 respondents skipped at least one software purchase to build with agentic coding tools — out of the 30-day window; admissible only as context, never as an anchor.
- https://hissingkitty.com/research/build-vs-buy-october-2026 — October 2026 edition of the SaaS build-vs-buy monthly report (builders who switched did not report saving money); host timed out on 2026-12-02 after two fetch attempts, so it is background, not an anchor.
- Northflank IDP build-vs-buy piece (2026-08-26/27) — vendor blog, out of window.
- Windows 11 coding-agent telemetry post (2026-11-16, 738 points) — adjacent but not a build-vs-buy anchor.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=3 candidates=2 heuristic=0.77-0.79 window=2026-11-02..2026-12-02 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

| Pair | Signals | Shared axis | Contrasting axis | Anchor URLs | Heuristic | Flags |
|---|---|---|---|---|---|---|
| 1 | #1 ⨂ #2 | economics_x_architecture | A: self-hosted infrastructure vs managed cloud services TCO | B: api ingestion and third-party service redundancy costs and fallback layers | https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345 https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor | 0.79 | - |
| 2 | #2 ⨂ #3 | economics_x_architecture | A: api ingestion and third-party service redundancy costs and fallback layers | B: internal tooling maintenance tax calculator with loaded salary rates | https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor https://kudmitry.com/articles/self-hosted-software-development-factory/ | 0.77 | - |

**Heuristic terms (advisory):**
- #1: token_coverage=0.5 intensity=0.86 angle_fit=1.0 contrast=1.0 → 0.79 (economics_x_architecture)
- #2: token_coverage=0.5 intensity=0.78 angle_fit=1.0 contrast=1.0 → 0.77 (economics_x_architecture)
<!-- synthesis-seed:end -->
| S1 | Corroboration rows added at article verification 2026-12-02 (draft-stage finds for signal #2, the Fireworks/Notion incident) | https://onthewire.ai/article/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts-notion-says | 2026-12-02 | Relay/onthewire and HackTrack corroborate the Notion disclosure: transcripts (including API keys) exposed via the third-party Fireworks integration, disconnect 11-03, keys revoked 11-11/12. | api ingestion and third-party service redundancy costs and fallback layers | corroboration |
| S2 | Internal corpus anchor (reader site) used as the article's internal link | https://aichieve.net/23-of-26-builds-saved-nothing/ | standing | Giniloh desk archive: AI build-vs-buy analysis finding 23 of 26 builds saved nothing — backs the self-host caution leg. | economics_x_architecture | internal |



| S3 | Corroboration row added at article verification 2026-12-02 (draft-stage find for signal #2) | https://hacktrack.io/blog/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts | 2026-12-02 | HackTrack corroborates the Notion/Fireworks incident: chat transcripts exposed via the third-party integration. | api ingestion and third-party service redundancy costs and fallback layers | corroboration |

