# Run detail: 2026-12-08 ai_observability_qa (news)
- Gate OK (supabase control). Window 2026-11-08→12-08; 7 queries (web×4, HN Algolia×2, arXiv API).
- Signals: 5 rows, all ≥64, spanning 4 domains; seeder rows=5 candidates=1 (#1⨂#4 advisory).
- Judge: adopted #1⨂#2 (arXiv 2612.03914 silent-instruction-overrides ⨂ HubSpotBench live-CRM eval), E8.5/A9/S8.5 → 8.7; beats best single 8.1 by 0.6; seeded pair scored 7.7 in runner-ups.
- Brief verifier HELD on C leg (1 verified) → added C1/C2 collision legs → PASS 8/8 VERIFIED.
- Review: 3 iterations (sources list markers, Flesch 49→52.3, playbook→field section). Review ACCEPTED (flesch 51.4, 861 words).
- Gate: all pass after adding inline internal link (/agent-failures-tests-stayed-green/) + why-clause.
- Publish: post 2003 live on aichieve.net (CMS), Supabase row 497e73f7, sitemap refreshed, auto-deploy pushed.
