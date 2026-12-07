# Run log: sales_order_service_level_otif — 2026-12-07 (news)

**Slug:** freight-cost-jump-carrier-count-trap · **Winner:** "Shippers Are Adding Carriers at the Exact Moment Their Biggest Player Is Cutting Them — Who Pays for OTIF Then?" (E8 A8 S8 → 8.0, Judge PASS)

## Derivation
- Gate: `generation_gate.py --mode news` → OK (Supabase control).
- Radar: 7 signals (window 2026-11-07→12-07) via supply_chain_intel MCP + web fan-outs. Seed: rows=7 candidates=0 (single-domain mix; advisory only).
- Judge adopted pair the token layer could not see: J&J Snack Foods FY26Q4 (distribution expenses +21.6% YoY, freight/fuel) ⨂ STG Logistics 2027 Shipper Playbook (52% of 500 shippers will add providers in 2027; 77% expect spend up).
- Fact check: 6 VERIFIED (3 per leg). Verified-brief parser defect fixed in scripts/brief_verifier.py: grader prompt now mandates `Claim <leg><n> [STATUS]` lines copied from each claim's `[leg]` tag; parser regex reads the bracketed status directly. Walls hit: supplychaindive 403 (twice), investors.jjsnack.com unreachable, morningstar 403 → anchors re-pointed to Yahoo Finance carry of the GlobeNewswire release + STG first-party page. APQC 90% median OTIF REMOVED (no retrievable primary in fetch set); article does not use it. J&J $51.3M/12.6%-of-sales cut (not retrievable in truncation window).
- Draft → 2 review holds (Flesch 35–45, undefined acronyms, missing enumeration) → manual readability fixes → reviewer ACCEPT on attempt 3 (Flesch 50.3) → shape fixed (why-clause in lead, inline internal link /supply-chain-operations/) → all gates PASS.
- Publish: WP post 1965 live on aichieve.net (category 10, vertical term 41, kind tag 43), Supabase row f4a44c9e-…-7d1ffbe79fa7, sitemap refreshed, auto-deploy pushed. CMS delivery verified.
- `run_pipeline.py finish` exits 1 on stale 2026-12-06 drafts of other verticals missing section markers (pre-existing; not this artifact).

## Still open
- CMS delivery reports 0 internal links despite the inline link in the body — the enrichment pass reports `0 internal link(s)`, worth a look next run.
- `synthesize_topics.py` seeded 0 candidates both times; domain mix of the window (supplychaindive-heavy) is the recurring cause.
