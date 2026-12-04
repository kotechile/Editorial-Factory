# Run detail — 2026-12-04, resilient_home_assets evergreen

- Mode: evergreen (generation gate ON at STEP 0).
- Topic: the 0–5 ft ember resistant zone (Zone 0) — what to remove and the Safer from Wildfires discount it now maps to. Chosen from the vertical's primary_angles + founder pillar; V2H and generator-vs-battery dropped (V2H already published 2026-10-09; generator-cost anchors unfetchable per casebook 2026-11-07).
- Brief: context/recon_proposals/2026-12-04_resilient_home_assets_evergreen_brief.md — 6 rows, 5 hosts (ibhs.org, wildfireprepared.org, insurance.ca.gov, iii.org, insurance.wa.gov), all figure-verified; verified copy kept as `_evergreen_verified_brief.md` so the same-day news track's `_verified_brief.md` was not clobbered.
- Gate: PASS (evergreen_gate 18:03 UTC).
- Draft: 1 review HELD (Flesch 49.3 + an overreached "plants carried fire" claim) → fixed wording/long-words → review ACCEPTED (flesch 52.2, 737 words).
- Gate battery: all pass (accessibility, shape, critic, headline 81/100, sources, voice, publish_gate).
- Title: "Your Ember Resistant Zone: What the Ignored 5 Feet Cost".
- Publish: post 512 live on wellroost.com; Supabase row ba840cc8-15fa-4de8-a89b-49c3980da8fe; sitemap refreshed; auto-deploy pushed.
- Defect found & fixed: featured image did not reach the first push (publish.py's image notes fall above the 25-line tail cut). Re-ran illustration_creator --apply (flux-2, 5 credits, media 514) then `wp_draft.py --slug ... --refresh-live` — featured media verified on the CMS and front. Lesson recorded via learn.py.
