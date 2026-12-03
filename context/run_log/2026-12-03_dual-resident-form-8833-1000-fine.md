# 2026-12-03 expat_cross_border_relocation evergreen — no publish (review gate)

- STEP 0 generation gate: OK (evergreen ON).
- Topic picked: treaty tie-breaker cascade + Form 8833 disclosure ($1,000 per failure), from the vertical's primary_angles ("bilateral tax treaties") + persona want. FEIE-vs-FTC scored 9.0 but was WITHDRAWN as a retread of 2026-10-22_your-130000-cap-costs-the-credit (inside 180 days).
- Evergreen gate: PASSED 2026-12-03T~19:47 (4 rows, 2 hosts: irs.gov p519 / about-form-8833 / tax-treaties + usukcrossbordertax.com quoting 2001 US/UK convention Art 4(4)). Verified brief: context/recon_proposals/2026-12-03_expat_cross_border_relocation_evergreen_verified_brief.md.
- Draft: context/drafts/2026-12-03_dual-resident-form-8833-1000-fine_draft.md (kind: evergreen).
- BLOCKER: scripts/article_reviewer.py (frontier deepseek-v4-pro) HELD on 4 runs (~10 attempts): rewrite drops house markers, re-adds "1040-NR", keyword 4x>3, and twice truncated (finish_reason=length). run_pipeline.py review --mode evergreen passes --mode as... (note: run_pipeline review does not accept --mode; it auto-picks draft by vertical).
- Outcome: NO PUBLISH. Nothing persisted. Lesson recorded via scripts/learn.py (pitfall).
