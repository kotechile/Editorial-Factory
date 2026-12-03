# Run log: demand_sensing_advanced_sop — 2026-12-03 — "Demand Sensing Payback Stops at Your Diesel Bill"

- Gate: `generation_gate.py --mode news` → OK (control=supabase, vertical=file).
- Sweep: supply_chain_intel MCP (10 items) + 3 web fan-outs. Signals file 6 rows, 2 domains; `synthesize_topics.py --seed` → rows=6 candidates=0 (recorded as input, not verdict).
- Judge: adopted pair the token layer could not see — Dollar Tree $40M-per-$1-gal diesel (supplychaindive, 2026-12-02) ⨂ Supply Chain Now AI-enabled→AI-native with Bayer Consumer Health (2026-12-02). Composite 8.0. Runner-ups answered in brief.
- Fact check: dual-anchor PASS — 3 VERIFIED claims per leg (Dollar Tree earnings-call figures; episode page framing), DemandForecast.ai 15-deployment 32% benchmark kept as corroborating background only (Oct 2026, out of window).
- Review: held 3× — Flesch 33.4→47.3, undefined-acronym ROI fight (title keyword gate vs acronym gate — resolved by switching primary_keyword to "demand sensing payback"), missing first-person cue; attempt 4 ACCEPTED (flesch 55.2, words 745).
- Gate: one `gate` call → shape FAIL (no inline internal link) → added inline link to `/forecast-accuracy-is-not-shock-protection/` → all gates pass.
- Publish: post 1924, category 10, vertical term 31, kind tag news(43), Supabase 51e63c38. Reviewer had retitled meta_title to "…ROI Dies" → SEO check failed on published copy → patched to "payback", re-pushed via wp_draft.py --refresh-live.
- Illustration: 3 failed commissions (legible lettering twice; missing light cue once), 4th accepted: clay_render matte truck+sensor module, 2400x1350, 18 credits, context/assets/illustrations/demand-sensing-roi-diesel-bill/featured.jpg. Refreshed to CMS.
- finish: verify.sh green (after observer-cue patches to draft + sitemap resync).

Defect worth a lesson: the reviewer's rewrite may change meta_title so it no longer carries primary_keyword — the review gates check the H1, the finish check reads frontmatter, so the miss only surfaces after publish.
