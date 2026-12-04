# Run log — 2026-12-04 · resilient_home_assets · solar-got-35-percent-pricier-bill-didnt-wait

**Mode:** news · **Gate:** generation_gate OK (supabase control) · **Window:** 2026-11-04 → 2026-12-04

## Derivation
1. Radar: 7 web queries + home_lifestyle_intel MCP sweep (10 items) → `context/recon_proposals/2026-12-04_resilient_home_assets_signals.md` (5 rows, all dated in-window; row 3 dated by its 2026-11-10 explainer, Reg 136 effective 2027-01-01 stated in claim cell; row 5 = dated background 2026-08-20).
2. Seeder: `synthesize_topics.py --seed` → rows=5 candidates=0 (legitimate — registry archetypes found no ≥2-token collisions across canarymedia/courier-journal/redfin/uphelp).
3. Judge (`…_angle_brief.md`): synthesis 1⨂2 (+3 as redirect leg), composite 8.3 (N=8.5 A=8.5 S=8) — tariff-inflated solar (38.5 ¢/W, +35% Jul→Oct) colliding with the PG&E $6/mo CPUC hike (approved 11-19, effective Jan), while Regulation 136 makes FORTIFIED roof discounts mandatory from 2027-01-01 (29%/43%/49% South-zone hurricane-share). Runner-ups scored and answered in brief.
4. Fact-check (`…_verified_brief.md`): all three legs fetched verbatim — Canary solar (Anza 38.5 ¢/W, Intertek forecast), Canary PG&E ($6/mo; $37–70 advocacy estimates, disputed), GNO Inc. Reg 136 guide (29% South Roof, links LDI benchmark page). Courier Journal fetch failed (403-class) — kept as corroboration only.
5. Draft → review: 4 held attempts (frontier rewriter invented [n] citations when the draft carried none; Flesch/long-word/PG&E/CEA acronym drift). Fix: citation markers + `## Sources` in the draft, plain-noun acronyms, primary_keyword title-matched. ACCEPTED on 5th run: hard=0, Flesch 53.6, rhythm 0.679→0.792.
6. Gate: all 7 gates pass (accessibility, shape, critic, headline, sources, voice, publish_gate). One inline internal link added to wellroost.com live page `/roofers-fight-the-15-year-roof-clock/` (200-verified).
7. Publish: post 509 live on wellroost.com CMS (status publish, vertical term 19, kind tag 28), 3 internal links written before `## Sources`, Supabase row a5540cb6 updated with enriched body, sitemap refreshed. Illustration: cinematic_still, flux (media 511, featured on CMS).
8. `finish` verify: my artifacts clean; residual FAILs are pre-existing stale drafts of other verticals (2026-12-03 winter-water markers/SEO keyword; dual-resident-8833 voice) — left per grandfathering convention.

## Lesson recorded
`scripts/learn.py` pitfall 2026-12-04: draft must carry [n] markers + `## Sources` before review; primary_keyword must appear in title; brief anchors must exist in the signals file.
