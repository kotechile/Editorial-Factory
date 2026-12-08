# Run log: enterprise_tech_leadership — 2026-12-08 — doordash-cut-ai-search-costs-98

**Mode:** news (gate OK at STEP 0, control=supabase)
**Sweep:** window 2026-11-08 → 2026-12-08; 11 queries (HN Algolia dated fan-out ×5 + point-filtered sweeps, 2 date-agnostic web fallbacks, 2 primary fetches). Signals file: 4 rows, 2 domains + HN.
**Seed:** `synthesize_topics.py --seed` → rows=4 candidates=0 (legitimate: collision is on where cost control lives, not archetype tokens — documented measurement-axis blind spot).
**Judge (§3.5 de-dup):** sibling vertical `personal_microeconomics_tinkering_tax` published the janlukas self-hosting anchor 2026-12-05 (giniloh.com) → demoted to corroborating only; synthesis DSG ⨂ Mistral Vibe ~8.1 fails the ≥0.3 precedence margin against the single-signal winner. **Winner: Single-Signal, DoorDash DSG (N9/A9/S8 → 8.7).**
**Fact-check:** 10 claims against the primary (careersatdoordash.com, 2026-11-30); 10 VERIFIED (2 design/limitation rows carry caveats), 0 REMOVED. Table 1 used as record over prose gloss.
**Draft:** pre-tuned (headline 100, accessibility PASS after glossing API/MCP and killing "test set", critic clean after bullet-period fix). `review` → frontier rewrite ACCEPTED first attempt; internal link re-inserted post-rewrite (the rewrite dropped it — publish gate caught it as HOLD, one fix).
**Gates:** `gate` — all 8 PASS after the link fix.
**Published:** `published/2026-12-08_doordash-cut-ai-search-costs-98.md`; WP post **2009** live (kind tag news=43, vertical term 17, featured media 2008, category 3); Supabase row 26dfb3e8-14a2-429f-8317-e4ba6576b353 (internal links written back); sitemap.json refreshed; auto-deploy pushed.
**Verify note:** `run_pipeline.py finish` (verify.sh) exits 1 on **foreign stale drafts** (`2026-12-06_same-1799-one-mower-mows-more_draft.md` etc., other verticals) missing section markers — not this run's artifacts; this run's own verify §2 checks passed at the draft gate.
