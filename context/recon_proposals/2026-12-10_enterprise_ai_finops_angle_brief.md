# Angle Brief — enterprise_ai_finops — 2026-12-10 — Synthesis (S1 ⨂ S2 ⨂ S3)

## Verdict
**Composite 8.8 → PROCEED** (≥ 8.0; beats the best single-signal candidate S1 at 8.2 by ≥ 0.3).
Emergence 9 (0.35) + Dual Authority 9 (0.30) + Tension 8.5 (0.35).

## Collision vector
**The "cheap frontier model" was never a price — it was a contract with an expiry date, and in the same two weeks the expiry dates started landing on readers' production traffic while the open billing standard that can price them by version shipped. Model cost risk has moved from a rate to a calendar.**

- S1 (Gemini 4 Argon/Carbon double on 2026-12-01 — verbatim on Google's model doc, markdown endpoint https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md): "Input price … $2.00 through November 30, 2026. $4.00 starting December 1, 2026"; output "$10.00 … $20.00 starting December 1, 2026"; caching "$0.10 … $0.20"; Batch and Flex both "$1.00 … $2.00"; Priority "$3.60 … $7.20" and "$18.00 … $36.00". Every tier on the card doubles on the same date.
- S2 (OpenAI retires gpt-5, gpt-5-mini, gpt-5-nano, gpt-5-pro, o3 and o3-pro on 2026-12-11 — verbatim table on https://platform.openai.com/docs/deprecations): all six rows carry shutdown date "Dec 11, 2026" with named replacements `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-luna` (pro variants via `reasoning.mode: pro` in the Responses API), notice dated Jun 11, 2026; the same page schedules Jan 14, 2027 shutdowns for GPT-4o/4o-mini/4.1/4.1-mini. (Secondary trackers report the replacement legs re-price upward — gpt-5-mini → gpt-6.1-terra at up to 4× input — treated as corroboration, not load-bearing.)
- S3 (FOCUS 1.5 ratified 2026-12-03, announced 2026-12-10 — https://focus.finops.org/focus-1-5-release-scope, which states "Current published version FOCUS 1.4 / 1.5 ratification 3 Dec 2026 / Public announcement 10 Dec 2026"; releases at github.com/FinOps-Open-Cost-and-Usage-Spec/FOCUS_Spec): the SKU Price dataset "carries a provider's prices on their own, separate from consumption: list and negotiated prices, the dates each applies…" — price history via each price's effective dates, and Rate Optimization to test "the rate already being paid … against the list price, the next quantity tier, or a contracted rate".

**Neither source states the thesis alone.** S1 is Google's rate card: it says nothing about migration or accounting. S2 is OpenAI's deprecation table: it prices migrations but says nothing about Google, or about how to record which rate applied. S3 is a specification: it meters but prices nothing. The synthesis is the reader's problem, which none of the three sells: your 2027 AI forecast cannot be built from any current price list, because every price list now carries expiry dates and hidden unit-of-measure drift — the bill is a function of *which date you ran on* and *which tokenizer counted your tokens* (S4: Anthropic 1.0–1.35× token inflation, corroborating leg), not of the headline rate.

## De-dup (prior 30 days)
No prior artifact on price-list expiry, forced-migration repricing, or FOCUS 1.5. Distinct from 2026-12-03 "Prompt Caching: Your Prompt Layout Costs 30x More" (caching layout, not rate expiry), 2026-12-03 "AI FinOps: 98% Meter AI" (State of FinOps adoption stats), 2026-11-26 "Your Pilot Needs a Scorecard" (MIT pilot stats). The 2026-12-09 build-vs-buy run used the Gemini doubling as one signal for an infra TCO angle; this piece is the FinOps/migration angle — different artifact, different vertical, and the Gemini figure is corroboration here, not the spine.

## Seed-block note
`synthesize_topics.py --seed` returned `rows=4 candidates=0` — mechanical, legitimate (the collision is between commercial documents and a specification; no archetype tokens shared, per the 2026-10-14 standing case). Scored under §2.5; block is fresh (rows=4 matches).

## Reader decision (enterprise_cai persona)
Before the next board ask: (1) freeze a price-version registry — record rate, tokenizer, cache tier and effective date per model ID alongside every production workload, the exact gap FOCUS 1.5's Price Sheet dataset is built to close; (2) re-estimate the Dec 11 OpenAI migration bill on the replacement's own rate card (gpt-5-mini legs are 4× input, not "same price, better model"); (3) treat any introductory rate older than 30 days as expired by default and model the doubled rate in the forecast now, because Google already published the doubling dates and OpenAI's deadline is tomorrow.

## Angle Type: Synthesis
Anchors:
1. https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md (2026-12-01 effective)
2. https://platform.openai.com/docs/deprecations (2026-12-11 effective)
3. https://focus.finops.org/focus-1-5-release-scope (1.5 ratification 2026-12-03)
4. https://docs.anthropic.com/en/docs/about-claude/pricing.md (tokenizer ~30%, corroborating)
