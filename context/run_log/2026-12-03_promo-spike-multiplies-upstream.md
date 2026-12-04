# Run log — 2026-12-03 · demand_sensing_advanced_sop · evergreen

**Topic:** Promo/seasonality shock (primary_angles #3) — sizing the pre-build and surge
reservation against upstream amplification and shelf burn.
**Why this topic:** Revives the angle the 2026-10-29 brief dropped at 7.0 ("no measured
peak-to-average anchor fetches") because three fetchable primary anchors now exist.
**Gate:** evergreen_gate PASS, 3/3 rows verified, hosts arxiv.org / spscommerce.com /
cpgscout.ai, de-dup named `2026-10-29_promo-spike-is-a-loan` (mechanism differs: pull-forward
accounting vs chain amplification + availability).

**Article:** "Promo Spike Planning: Your Spike Multiplies 427× Upstream"
`published/2026-12-03_promo-spike-multiplies-upstream.md` (kind: evergreen).

**Pipeline:** draft v1 held (flesch 15–29, reviewer hard fails). Fix class: the draft
authored at Flesch 15 — sentence mean 38.9 — made every frontier attempt start under the
50 floor; rewritten short-sentence (Flesch 59.3, sentence mean 15.6, acronyms glossed
"Full Name (ACR)") the reviewer ACCEPTED on attempt 1. critic bullet rule: one figure per
bold lead-in ("81× from four tiers of 3" → "81× upstream"). Gate PASS all 8 checks.

**Persist:** post 1932 (publish) on CMS, live on aichieve.net, category 10, vertical term
31, evergreen tag 44, featured media 1931, Supabase row 2bb203a5-39b0-434a-ad8f-adfb37c3a260,
sitemap refreshed, auto-deploy pushed. Inline internal link → /forecast-accuracy-is-not-shock-
protection/ verified live (200; the publish report's "0 internal link(s)" counts only the
generated Related-reading block — context/internal_links.json had no qualifying candidates).

`run_pipeline.py finish` exits 1 sweeping other verticals' stale drafts
(winter-water, dual-resident-8833) — not this vertical's artifacts; calendar row written by hand.
