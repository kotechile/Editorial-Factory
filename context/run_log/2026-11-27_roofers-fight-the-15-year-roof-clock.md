# Run log: resilient_home_assets news — 2026-11-27 (roofers-fight-the-15-year-roof-clock)

Gate: `generation_gate.py --mode news --vertical resilient_home_assets` → GENERATION OK (control=supabase).

## Sweep
Window 2026-10-28 → 2026-11-27. 11 inputs: 1 Home & Lifestyle MCP pull (10 items, 3 on-axis, 7 off-vertical noise), 7 date-agnostic web fan-outs across the primary angles, 3 primary reads (Insurance Journal, Canary Media, Insurify), 2 publisher-date confirmations (IJ URL date 2026-11-09; GlobeNewswire dateline 2026-11-13 via Yahoo + Fidelity feed). Signals file: `context/recon_proposals/2026-11-27_resilient_home_assets_signals.md`, 4 rows (IJ 88, RAIO 80, Maine heat-pump rate 76, CEC V2H convening 64). Seeder: `synthesize_topics.py --seed` → **rows=4 candidates=0** (no archetype spans a trade-association protest and a product launch); recorded as input, the Judge still scored the cross pair.

## Judge (§2.5)
Winner: **single-signal, `roofers-fight-the-15-year-roof-clock`**, published as "Your 15-Year Roof Loses Its Discount" (N8.5/A8.5/S8.5 = **8.5**). Runner-ups answered in the brief: synthesis ARMA ⨂ RAIO 8.3 (fails the +0.3 precedence margin, storage leg leans on the 2026-10-30 battery artifact), RAIO alone 7.9, Maine rate 7.5, CEC V2H 6.9. §3.5 de-dup: last-30-day artifacts (Dove Fire moratorium, vent screens, claim clocks, hook-up queues, battery gap, Class 4 shingle) and sibling `your-49-discount-isnt-all-roof` (10-21) checked — none owns the 15-year eligibility thesis; corpus grep for 15-year/roof age/ARMA → 0 artifacts.

## Fact check
`2026-11-27_resilient_home_assets_verified_brief.md`: 9 rows, all VERIFIED (5 on the bulletin PDF + program page, 4 attributed via Insurance Journal with explicit attribution rulings). IBHS bulletin TB FH 2026-03 fetched in full: "First Release: September 29, 2026", 15-year limit, effective 2027-01-01, no shortening of pre-2027 terms, unknown-install-date → one term ≤5 years. IBHS release fetched: 100,000 designations 2026-05-20. Rulings: the in-window event is ARMA's pushback (11-09), the bulletin is September provenance; the limit is designation *eligibility*, not a replacement mandate; term (5y) vs eligibility (15y) never merged; FL/TX/VA counts attributed to IJ; the 100k figure is May context only.

## Draft → final
Draft pre-tuned to gates PASS (headline 100/100 STRONG "Your 15-Year Roof Loses Its Discount", lead_ok true, shape/critic/accessibility PASS, earned inline link `/your-49-discount-isnt-all-roof/` probed 200). `article_reviewer.py` (frontier): 1 + 3 attempts, all HELD on the Flesch floor (38.8/37.6/48.8/45.7) with rhythm healthy — the quoted rule text and two long entity names cost ~8 Flesch points. Took reviewer attempt 1 as base and hand-repaired per house precedent (entity grounding restored, dates stated once, plain-word swaps: insurers→carriers, premium discount→discount, underwriting→rate rule, weathered→rode out). Final gates: accessibility **PASS Flesch 50.1** (791 words; target-60 advisory), critic ok, shape ok, headline 100/100 lead_ok true, source_gate PASS, voice clean for this artifact, `review_audit` PASS (6 figures/4 citations/4 quotes/4 sources preserved), publish_gate PASS.

## Persistence
PUBLISHED → `published/2026-11-27_roofers-fight-the-15-year-roof-clock.md` (kind: news); Supabase row `f02b7fdf-29fc-47f1-878e-44a779516599` (body written back after link curation); WordPress post **494** on cms.wellroost.com, status publish, category 4, vertical term 19, kind tag 28 (news), featured media 493, internal-links block (3 links) stamped and written back to the row; sitemap refreshed; auto-deploy pushed. Reader surface: https://wellroost.com/roofers-fight-the-15-year-roof-clock/ answered 404 then **200** on the static rebuild (~2 min) with its own `<h1>`, hero as og:image, the earned link and roof-overlap related links. No social distribution (channel removed 2026-10-06).

## Lessons recorded
pitfall (resilient_home_assets): budget Flesch plain-word swaps before the first accessibility run — three reviewer attempts died on the floor with rhythm healthy. host: bigbattery.com fetchable; finance.yahoo.com fetchable (GlobeNewswire mirror).

## Open items (reported, not fixed)
(a) repo-wide reds pre-existing: `test_illustration_overlay.py` (4 failures) and the voice gate's 25 problems in other verticals' drafts; (b) internal_links block justified 2 links on the single token "roof" — the shared scorer weakness AGENTS.md names; the earned inline link is in the body; (c) Insurify page carries no visible publish date — kept out of rows.
