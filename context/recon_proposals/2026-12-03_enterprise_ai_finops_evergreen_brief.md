# Evergreen Brief: enterprise_ai_finops — 2026-12-03
**Archetype:** evergreen
**Vertical:** enterprise_ai_finops
**Persona:** enterprise_cai
**Decision the reader is facing:** How to lay out an enterprise agent's prompt — what goes in the static prefix, where the dynamic content sits, and which provider's cache to build for — because the same 50K-token context can cost 10x more per call if it misses the cache.
**Durability:** Prefix caching mechanics (static-first layout, minimum cacheable prefix, TTL economics) are provider contracts that change on quarters-long cycles, not news. All prices stated "as of 2026-12-03" from the providers' own live pricing pages.
**De-dup:** Nearest prior artifact: "Your AI Forecast Expires December 1: the Bill Doubles" (2026-11-26), which covered peak/off-peak scheduling, not prefix layout; and "AI FinOps: 98% Meter AI. What About the Value" (2026-12-03, news track), which is about metering, not caching. This brief covers prompt-prefix economics and layout stability — unaddressed in the last 180 days of this vertical.
**Thesis:** The largest single input-cost lever in an enterprise agent stack is prompt layout, not model choice: putting everything mutable at the *end* of the prompt converts repeated 50K-token contexts into cache reads priced at 10x–50x less than cache misses, and one misplaced dynamic field silently forfeits the discount.

**Lead:** The vertical's own `primary_angles` in `context/verticals.json` list "prompt prefix caching economics and layout stability" — chosen over the two angles already covered on 2026-11-26 (pilot scorecard) and 2026-12-03 (metering/value).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Anthropic docs — Prompt caching | https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching | 2026-12-03 | Cache reads cost 10% of base input price (25% premium on 5-min cache writes; 1-hour TTL write costs 2x base) | vendor claim |
| 2 | OpenAI docs — Prompt caching | https://platform.openai.com/docs/guides/prompt-caching | 2026-12-03 | Cached input is "discounted up to 95%"; in-memory cache entries last typically 5–10 minutes inactive, up to 24 hours | vendor claim |
| 3 | DeepSeek API docs — Models & Pricing | https://api-docs.deepseek.com/quick_start/pricing | 2026-12-03 | deepseek-flash peak input: cache hit $0.006/M vs cache miss $0.30/M (50x delta); deepseek-v4-pro hit $0.044/M vs miss $1.32/M (30x) | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Prompt prefix caching economics and layout stability | 9 | 9 | 9 | 9 | 9.0 | **winner** |
| Cost per resolved work-unit (CRW) economics | 8 | 8 | 6 | 7 | 7.6 | dropped — no measured per-work-unit dataset available this run |
| Amortized HITL labor overhead | 8 | 9 | 6 | 7 | 7.6 | dropped — anchors are internal, not citable primaries |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:354241bc34" dedup="matched a prior artifact: 2026-11-26" window_days=180 checked_at=2026-12-03T18:02:06+00:00 -->
<!-- evergreen-gate:end -->
