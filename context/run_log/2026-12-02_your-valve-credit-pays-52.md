# Run log — 2026-12-02 property_loss_insurance_mitigation evergreen: your-valve-credit-pays-52

**Mode:** evergreen (skill `skills/evergreen_topics.md`). STEP 0 generation gate: OK (Supabase control, vertical on).

**Topic lead:** vertical `primary_angles` — "water-loss claim math: annual incidence, deductible, and the payback period on an automatic shutoff valve" — un-taken by the prior seven briefs.

**Brief:** `context/recon_proposals/2026-12-02_property_loss_insurance_mitigation_evergreen_brief.md` — gate PASS (3 sources / 3 hosts: iii.org, latentinsure.com, epa.gov; de-dup matched 2026-11-18). Candidate scores: valve payback 8.5 winner; wildfire defensible-space dropped (hosts unreachable); flood gap dropped (floodsmart unreachable + covered 10-28).

**Verified brief:** `context/recon_proposals/2026-12-02_property_loss_insurance_mitigation_evergreen_verified_brief.md` — 5 rows + 1 derived row. Anchors: Triple-I 2020–2024 water damage and freezing 1.42 per 100 house-years / $17,240 severity; $1,737 average premium (2025); Latent (broker, labeled vendor claim) $1,500–$3,500 installed, 3–10% credits (July 2026); EPA WaterSense 9,300 gal/yr.

**Thesis:** the credit alone is $52–$174/yr → 8.6–67-yr payback; the case is the $245/yr expected claim (payback 3.6–14.3 yrs) plus carrier requirements on large/seasonal homes.

**Review:** frontier rewrite attempt 1 HELD (nuanced-takeaway lacked a first-person sentence — the offline regex needs `my take|I …`, "My rule" does not match). Hand-repaired: moved the "My take" cue to open the section, split stacked [2][3] citations, numbered the three watch items as bolded `1. **…**` list lines, added the shape-gate inline internal link (`/calculators/claim-or-self-pay/`), filled the empty `## Sources` list.

**Gates:** all pass (accessibility, shape, critic, headline, sources, review_audit, voice, publish_gate).

**Publish:** WP post 500 live (status publish, vertical term 21, category 2, evergreen tag 29) on cms.wellroost.com; Supabase row 9ff9d192-19bc-4c1b-8aa1-a002739fdfc7; sitemap refreshed; auto-deploy pushed to wellroost front. 3 internal links stamped (your-3rd-claim-counts-storm-doesnt, your-49-discount-isnt-all-roof, your-5-deductible-risks-your-claim); block is site-relative, so the connector's "0 internal link(s)" line counts absolute URLs only.

**Illustration:** first publish pass produced no image (no `featured image` note in the log — apply_illustration notes not surfaced by run_pipeline publish). Recovered by `illustration_creator.py --apply`: art director refused attempt 1 (no light direction), attempt 2 commissioned cinematic_still on flux-2 (task b3d6c602…, sha256 a84de6ec…, 2400x1350), overlay applied bottom-left. Body re-pushed with `wp_draft.py --slug your-valve-credit-pays-52 --refresh-live` — featured media 502 attached.

**Lesson:** recorded via learn.py (pitfall: run_pipeline publish does not surface apply_illustration notes; check `context/assets/illustrations/<slug>/` exists before declaring done; re-push with wp_draft --refresh-live, which is idempotent by slug).
