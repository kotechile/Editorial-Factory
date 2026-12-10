# Verified Brief: enterprise_ai_finops — 2026-12-10

**Angle Type:** Synthesis · **Persona:** enterprise_cai · **Surface:** enterprise AI FinOps
**Decision the reader is facing:** Freeze a price-version registry, re-estimate the Dec 11 OpenAI migration bill on the replacement's own rate card, and model doubled rates in the 2027 forecast now.
**Thesis:** The "cheap frontier model" was never a price — it was a contract with an expiry date, and those expiry dates are now landing on production traffic while FOCUS 1.5 ships the standard that can price models by version.

| # | Source | URL | Retrieved | Figure | Measured | Class |
|---|---|---|---|---|---|---|
| 1 | Google Gemini 4 Argon model doc | https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md | 2026-12-10 | Input $4.00 / Output $20.00 per 1M tokens (Paid Tier) | Current card shows $4.00 input, $20.00 output | primary (ai.google.dev) |
| 2 | Google Gemini 4 Argon model doc | https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md | 2026-12-10 | Context caching $0.20 / 1M tokens, implicit only | Matches card | primary (ai.google.dev) |
| 3 | Google Gemini 4 Argon model doc | https://ai.google.dev/gemini-api/docs/models/gemini-4-argon.md | 2026-12-10 | Deprecated effective Dec 15, 2026; auto-routes to gemini-4-carbon at Carbon rates | Matches callout and Versions row | primary (ai.google.dev) |
| 4 | FOCUS 1.5 release scope | https://focus.finops.org/focus-1-5-release-scope | 2026-12-10 | 1.5 ratification 3 Dec 2026; public announcement 10 Dec 2026 | Matches verbatim | primary (FinOps Foundation) |
| 5 | FOCUS 1.5 release scope | https://focus.finops.org/focus-1-5-release-scope | 2026-12-10 | SKU Price dataset: list and negotiated prices, dates each applies, quantity tiers; rate tested against list price, next tier, or contracted rate | Matches; dataset is published **as a preview** | primary (FinOps Foundation) |
| 6 | Anthropic pricing doc | https://docs.anthropic.com/en/docs/about-claude/pricing.md | 2026-12-10 | Newer tokenizer (Claude 4.7+) produces ~30% more tokens for same text; exact increase depends on content/workload | Matches prose | primary (Anthropic) |

## Verification rulings

- Claim A1 [FLAGGED] — Current prices $4.00 input / $20.00 output match the card, but the source contains no $2.00/$10.00 introductory rates and no "doubling on December 1, 2026" language.
- Claim A2 [FLAGGED] — Caching $0.20 matches; Batch/Flex ($1.00→$2.00) and Priority ($3.60→$7.20 / $18.00→$36.00) tiers do not appear in the fetched text, and no same-date doubling is stated.
- Claim B1 [UNVERIFIED-BY-WALL] — Deprecations URL returned HTTP 200 but only site navigation boilerplate; no deprecation table with gpt-5/o3 shutdown rows or replacement model names was retrievable. Not evidence the claim is wrong.
- Claim B2 [UNVERIFIED-BY-WALL] — Same fetch returned no deprecation table content; Jan 14, 2027 GPT-4o/4.1 shutdown rows and the Jun 11, 2026 notice date could not be checked.
- Claim bridge1 [FLAGGED] — Ratification 3 Dec 2026 and announcement 10 Dec 2026 match verbatim, but the page states "Current published version FOCUS **1.5**", not FOCUS 1.4 as the claim asserts.
- Claim bridge2 [VERIFIED] — SKU Price dataset description matched: list and negotiated prices, the dates each applies, quantity tiers, and rate-optimization comparisons against list price, next quantity tier, or contracted rate.
- Claim bridge3 [FLAGGED] — "~30% more tokens" matches, but the source states the exact increase depends on content and workload; the specific 1.0–1.35× range is not in the doc.

**Discrepancies to record:**

- **Leg A:** The fetched Gemini 4 Argon doc contradicts the brief's S1 framing. The card shows only the *current* prices ($4.00/$20.00/$0.20 caching) with no introductory rates or doubling dates. Worse, the doc's own deprecation callout says Argon is deprecated **December 15, 2026**, auto-routing to Gemini 4 Carbon at Carbon rates — a different date and mechanism than the brief's "every tier doubles December 1." The brief's "$2.00 through November 30, 2026" pricing history is not retrievable from this primary source. The collision-vector sentence "Every tier on the card doubles on the same date" must be cut or re-sourced.
- **Leg B:** Both OpenAI deprecation claims are UNVERIFIED-BY-WALL — the page fetched as navigation chrome only. The brief's S2 leg (six-model shutdown Dec 11, 2026, named gpt-6.1 replacements, Jan 14, 2027 GPT-4o rows, Jun 11, 2026 notice) cannot run as written; re-fetch or drop before publication. The reader-decision item "(2) re-estimate the Dec 11 OpenAI migration bill" and "OpenAI's deadline is tomorrow" both rest on this unverified leg.
- **Leg bridge (FOCUS):** Table-vs-prose divergence per the table-of-record rule: the release-scope page's own header reads "Current published version FOCUS 1.5" while the brief (and claim) says the page lists 1.4 as current. Correct the brief to say FOCUS 1.5 is the current published version. Also note the SKU Price dataset is a **preview** — "may change in the next version without a deprecation notice" — which weakens any framing that the standard has fully "shipped" for price history.
- **Leg bridge (Anthropic):** The 1.35× upper bound is an extrapolation, not a sourced figure. Rewrite as "approximately 30% more tokens, varying by content" or source the 1.35× figure separately. The corroborating-tokenizer sentence in the collision vector should be softened accordingly.
