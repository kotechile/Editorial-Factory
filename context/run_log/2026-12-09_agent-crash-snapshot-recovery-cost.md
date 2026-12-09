# Run log: agentic_resilience_failure — 2026-12-09 — agent-crash-snapshot-recovery-cost

## Chain
1. STEP 0 generation gate: OK (news mode ON, control=supabase).
2. Radar: 6 web searches; 6 rows written → data-agent.co row 404'd on fetch, dropped, re-seeded (rows=5 candidates=0). Host ledger: data-agent.co = unreachable (learn.py).
3. Judge: seeded pair (audit-log ⨂ acquisition) had already been dropped with its 404'd leg; Row1⨂Row2 rejected (both legs measure the same plane). Single winner: arXiv 2612.00477, N9/A10/S8 → **9.0**; arXiv 2611.07140 (8.6) carried as tension leg. De-dup: no overlap with 2026-11-25 (detection latency) or 2026-11-18 (steering/timeout).
4. fact_check: 11 rows written, 10 VERIFIED / 1 FLAGGED (Conf42 on-stage survey provenance — texture only). Anchors quoted verbatim from fetched arXiv abstracts + Conf42 transcript.
5. story_drafter: 3 gate attempts HELD (Flesch 34.7); humanize_one/humanize_path: 3 more FAILs (35.0–37.6). Root cause: gate wants ASL ≪22 and low polysyllable load; the frontier rewrite kept ASL 22+. **Hand repair:** manual rewrite splitting sentences (ASL 14.0) → Flesch 53.3 PASS. **Note:** source titles in the drafter's file were invented ("Lossless Recovery of Crashed LLM Agents…" / "Majority Voting and the Limits…") — corrected to the real arXiv titles by hand. PITFALL worth a skill lesson: never trust drafter-generated source titles; copy them from the fetched record.
6. gate: 2 review_audit holds (missing first-person cue in tension + nuanced-takeaway; self-graded `## Gate report` section) → fixed by hand → 8/8 PASS.
7. publish: WP post **2084** live on cms.giniloh.com (status publish, kind tag 43 'news', vertical term 15, category 9), Supabase row e97c949e, sitemap refreshed, auto-deploy pushed. 3 internal links stamped + written back to the Supabase row.
8. Illustration: attempt 1 refused ×1 (light direction missing) → attempt 2 commission OK: document_flatlay / flux-2, 2400×1350, 5 credits, typography overlay applied; wp_draft --reimage uploaded media 2086, featured_media switched, verified on CMS (403,272 bytes).

## Result
- Artifact: context/drafts/2026-12-09_agent-crash-snapshot-recovery-cost_final.md → published/ (via publish.py), WP post 2084.
- CMS: https://cms.giniloh.com/2026/12/09/agent-crash-snapshot-recovery-cost/
- Reader: https://aichieve.net/agent-crash-snapshot-recovery-cost/
- Supabase: e97c949e-5409-472d-9c0a-d85982142dd9 (metadata.wordpress + metadata.illustration recorded).
