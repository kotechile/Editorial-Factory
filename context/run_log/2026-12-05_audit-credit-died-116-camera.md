# Run log: home_diagnostics_tech — 2026-12-05 — audit-credit-died-116-camera

- **Mode:** news · **Gate:** generation_gate OK at 11:31 UTC (control=supabase).
- **Radar:** 30-day sweep; MCP feed 10 candidates, mostly off-vertical; 4 kept (≥60 intensity).
- **Synthesis (Judge §2.5):** seeder returned rows=4 candidates=0 (mechanical; legitimate). Pair
  asserted by the Judge: IRS 25C termination (incl. the $150 audit credit, verified on IRS.gov
  2026-12-05) ⨂ EIA Winter Fuels Outlook 2026–27 (electric-heat +4%, $1,196; verified on EIA.gov).
  Composite 8.3 (E8/A9/S8) vs best single 7.2 → PASS. PG&E + Section 232 solar rows demoted to
  corroborating: sibling `resilient_home_assets` published `solar-got-35-percent-pricier-bill-didnt-wait`
  on the same front 2026-12-04 (§3.5 sibling rule).
- **Draft:** 2026-12-05_audit-credit-died-116-camera_draft.md. Structural gates: Flesch worked from
  44→50.6 (floor 50); headline `Your Audit Credit Died: Why a $116 Camera Wins` 100/100; RESNET
  18°F differential re-anchored to DOE Building America (was an unverifiable 15°F blog figure).
- **Review (frontier):** attempt 1 HELD (rewrite Flesch 49.8, rhythm sd regression); draft reworked
  per the report (blower-door glossed with meaning, "roughly a third" → $150-of-$437 arithmetic,
  "professionals I read" → auditors, timeline stated once); attempt 2 ACCEPTED (Flesch 51.2, 813 words).
- **Gates:** all pass (accessibility, shape, critic, headline, source, publish) — the final's
  missing inline link was restored (`/categories/energy-efficiency/`, hub-justified, HTTP 200).
- **Published:** live WP post 521 on wellroost.com (kind tag 28, vertical term 27), Supabase row
  de4975de-cc9d-42cc-828a-d3b1d7a0f006, sitemap refreshed, auto-deploy triggered. Front-end
  /audit-credit-died-116-camera/ returned 404 at 12:0x UTC pending the Coolify redeploy.
- **DEFECT — featured image:** kie.ai generation failed 3× at publish and again 3× on manual rerun
  (task IDs d8274f06…/7352043a…/ab628f5c…/2eeab1a3…/bcdae792…/8a790049…/1ef033bd…/68a1fd75…, all
  "Internal Error" at the gateway, both flux and attempted nano-briefs). Two `--style` retries
  (editorial_macro → flux, same gateway errors; component_assembly → art-director refused the
  brief as an invented instrument before generation). The article is live without a header image;
  a later run should re-run `illustration_creator.py published/2026-12-05_audit-credit-died-116-camera.md --apply`
  once the gateway recovers (idempotent by digest).
- **Lesson recorded:** scripts/learn.py (kind host) — kie.ai gateway-wide Internal Error.
