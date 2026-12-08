# Signals: enterprise_tech_leadership — 2026-12-08
**Window:** 2026-11-08 → 2026-12-08
**Queries run:** 11 (HN Algolia dated fan-out ×5 angles + 2 broad point-filtered sweeps; web_search ×2 date-agnostic fallbacks; 2 primary fetches)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | DoorDash ships Decoupled Search Grounding (DSG) | https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/ | 2026-11-30 | In QIU evaluation, DSG matched or slightly exceeded native-search accuracy while cutting search costs by more than 98%; on HotpotQA, Claude Sonnet 4 with native search violated an explicit "answer only" instruction 78.1% of the time; grounding moved from inside the model provider's API into a shared MCP gateway with cache and provider fallback | AI ROI | 85 |
| 2 | "AI made self-hosting fun again" — first-person repatriation of the home lab | https://janlukas.blog/posts/ai-self-hosting | 2026-11-26 | A long-time self-hoster who had drifted into pure maintenance reports AI agents removed the friction (NixOS config, bootc image build took "half a day... without AI... probably at least a week"), so owned-infrastructure experimentation resumed; ironic dependency inversion: big-tech AI is reducing dependence on big-tech SaaS | cloud repatriation | 75 |
| 3 | Mistral launches Vibe, a coding agent aimed at large existing codebases | https://mistral.ai/products/vibe/ | 2026-12-05 | Vendor positions the agent explicitly for "chonky codebases" — big, old, non-greenfield monoliths that prior coding-agent tools targeted poorly; states a design (product page), not a measurement | monolith vs microservices | 65 |
| 4 | HN thread on DoorDash post (268 points, 2026-11-30) | https://news.ycombinator.com/item?id=50703563 | 2026-11-30 | Community reaction concentrates on cost control and the 98% figure as the headline takeaway; discussion thread is engagement evidence, not a measurement | AI ROI | 70 |

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=4 candidates=0 heuristic=- window=2026-11-08..2026-12-08 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

## Dated background
- HN thread on self-hosting post, 1182 points (2026-11-26): https://news.ycombinator.com/item?id=50660180 — engagement corroboration only; blog post is the anchor.
- Northflank explainer (evergreen, no publication date found): https://northflank.com/blog/cloud-repatriation — not an in-window row.

**Dating note:** Row 1 dated from the article itself and the HN item (2026-11-30); row 2 from the post's own date; row 3 from Mistral's product page (undated page, HN Launch-adjacent coverage dated 2026-12-05, observation date used); row 4 from the HN item timestamp. All four inside the window.
