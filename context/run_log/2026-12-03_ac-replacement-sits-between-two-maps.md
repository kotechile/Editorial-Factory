# Run log — 2026-12-03 · home_ops_execution · ac-replacement-sits-between-two-maps

## Derivation
- STEP 0 gate: GENERATION OK (supabase control, vertical file), exit 0.
- Radar: `scripts/home_lifestyle_intel_client.py --recent 30` → 10 candidates; wrote `context/recon_proposals/2026-12-03_home_ops_execution_signals.md` (5 in-window signals; dropped Remodelista product roundups, CCS demo).
- Seed: `synthesize_topics.py --seed` → `candidates=0` (no archetype tokens for a state mandate ⨂ county siting map); Judge asserted pair per §2.5.
- Judge: S1 (WA AC-to-heat-pump code) ⨂ S3 (Bannock reversal + 25% county map) → E 8.5 / A 8 / S 8.5 = **8.3 ≥ 8**.
- Fact check: all three Canary pages fetched 2026-12-03. Corrections enforced: WA is a push with an escape valve (AC + duct/attic air-sealing), effective May 2027, not a mandate; county bans are utility-scale siting, not rooftop; Bannock vote Tuesday 2026-12-01, council Monday 2026-11-30. $2,260 traced to the SBCC-commissioned PDF (sbcc.wa.gov).
- Draft → review: 3 review rounds. Root failure class: reviewer rewrites dropped the "air conditioner (AC)" gloss → accessibility FAIL; fixed by removing bare "AC" tokens from the body entirely (title re-cut to "Your Air Conditioner Breaks: $2,260, Two Maps", headline 100/100, lead_ok True). Attempt 3 ACCEPTED, 0 hard, 0 regressions, Flesch 54.5.
- Gates: all 8 pass (accessibility, shape, critic, headline, sources, review_audit, voice, publish_gate).
- Publish: featured image FAILED the first picture-desk review (generated legible lettering) → published without a header rather than shipping a bad image; retry passed (studio_object, flux-2, sha256 9fc68732, 5 credits, task 3b6f0cac). Post 503 created live on wellroost CMS, then refreshed with featured media 505 via `wp_draft.py --slug … --refresh-live`. Supabase row 0af93677, sitemap refreshed, auto-deploy pushed.

## Pitfalls recorded via learn.py
1. Review-loop AC-gloss churn (host): draft bodies should avoid bare acronyms that depend on a comma-appositive gloss; the Stylist's paraphrase drops the gloss and the gate re-fails.
2. publish.py image retry needs a deliberate refresh: `wp_draft.py --slug <slug> --refresh-live` re-pushes body + featured media to the live post.
