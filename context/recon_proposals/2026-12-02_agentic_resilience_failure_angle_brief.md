# Angle Brief: agentic_resilience_failure — 2026-12-02

**Headline (working):** Rollback Is Shipping. Judgment Isn't: The Human Check Undo Didn't Remove
**Angle Type:** Synthesis
**Synthesis anchors:** #1 Basis/AWS verified S3 compensator (https://www.basis.ai/blog/undo-for-agents/, 2026-11-17) ⨂ #2 "No Free Lunch, No Free Rollback" reversibility thesis (https://dorcohen.dev/posts/no-free-lunch-no-free-rollback/, 2026-11-15)

**Judge scoring (§2.5):**
- Seed result: `rows=4 candidates=0` (heuristic `-`) — recorded as an input. The collision is on a measurement-and-budget axis (rollback coverage vs. the human attention it leaves standing), not archetype vocabulary, so the token layer is blind by design. Judge asserts the pair.
- Emergence (0.35): 8.5 — Basis proves the undo button works (13/31 tasks completed-and-restored, zero errors across 1,860 evaluations vs 43 errors unverified); the session data says 91.5% of resolved agent failures still needed a human correction and 90.5% of pushback was effort and trust, not damage. Neither source states the resulting thesis: undo makes the *attempt* cheap and leaves the *judgment* as the budget.
- Dual Authority (0.30): 8.5 — both legs primary and dated in-window (basis.ai `article:published_time` 2026-11-17; dorcohen.dev 2026-11-15), every figure load-bearing drawn from the source's own tables/citations.
- Tension & Shareability (0.35): 8.0 — forces the infra reader to decide where engineer time goes: not on hand-rolling rollback, but on the attempt-judging loop undo doesn't touch.
- **Synthesis Composite: 8.3 ≥ 8.0** — proceeds (precedence: best single-signal candidate scored 7.6 on #1 alone; margin 0.7 ≥ 0.3).

**Thesis:** 2026 is the year agent rollback became real infrastructure — formally verified compensators (Basis×AWS), deterministic-rollback MCP airlocks (Rollikey, 2026-11-30). But the same window's session data shows what undo does not fix: every attempt still needs a judge. The engineering shift is from preventing mistakes to buying back attempt capacity — and the scarce resource re-arms as human attention on "is this the right attempt?".

**Corroboration row:** #3 Suncly MCP Reliability Index (https://fomo.observer/suncly-launches-ai-agent-reliability-index-with-cloudflare-topping-blind-spot-list/, 2026-11-26): 74% of 432 registry MCP servers won't answer "what can an agent do?" pre-login; 18 of 25 best-known responders leave at least one input undescribed; Cloudflare 100% missing across 407 tokens — an agent can't even know what it's about to undo. #4 Rollikey (https://github.com/rollikey/rollikey, 2026-11-30): the compensator pattern shipping as a 60-second airlock.

**Runner-ups (answered):** Pair #1 ⨂ #3 (compensator vs. undescribed tool surface) scored 8.0 — strong but the second leg is a first-edition student audit, thinner authority than the 20,574-session leg; kept as corroboration. Seed helper returned candidates=0 on all pairs (vocabulary blindness on measurement axes) — recorded per §2.5 as an input, not a verdict.

**Persona:** infra_engineer, decision: where to spend engineer time as rollback commoditizes.
**Freshness:** all anchors 2026-11-15 → 2026-11-30, inside window 2026-11-02 → 2026-12-02.
