# Run log: expat_cross_border_relocation — 2026-12-10 — malaysia-digital-nomad-visa-4-years

Window 2026-11-10 → 2026-12-10. Gate OK at STEP 0 (Supabase control, generation ON).
9 queries → 4 in-window signal rows (Intensity 64–88) in
`context/recon_proposals/2026-12-10_expat_cross_border_relocation_signals.md`.

Seeder history: first seed rows=5 candidates=0 — MDEC announcement (2026-10-29) and the
mtbonnell read-out (2026-11-09) sat outside the window; mtbonnell moved to Dated background,
row 1 dated by its in-window write-up (Freaking Nomads, "as of 19 Nov", per the status-page
convention), row 2 (IRS IR-2026-133, event 2026-11-05) dated by the in-window explainer
(2026-11-25, WordPress date field). Re-seed → rows=4 candidates=3 (pair 1×2 heuristic 0.96).

Judge (§3.5 de-dup): the FEIE leg was refused — the 2026-11-12 run already rejected the 2027
FEIE as a §911 retread ("three §911 pieces in five weeks") and the IRS release predates the
window; pair #1 (0.96) and #2 (0.80) rejected on that leg. Winner: **Single-Signal**,
Malaysia DE Rantau overhaul, N9/A9/S8.5 → **8.9** (synthesis would need ≥ 9.2 to displace).
Brief: `context/recon_proposals/2026-12-10_expat_cross_border_relocation_angle_brief.md`.

Fact check: MDEC announcement page + Enhanced Framework FAQ fetched directly (pdftotext);
12 rows — 11 VERIFIED, 1 DERIVED ($2,500/month worked example), 1 FLAGGED (Thailand/Taiwan
comparisons — aggregator only, barred with a binding ruling). No invented figures.

Draft → review: three HELD attempts (quoted-source-alteration flag on a paraphrase, Flesch
48.9 on the rewrite, and the DE-acronym loop — the humanizer normalizes "De Rantau" to
"DE Rantau" and discards the paren gloss for an em-dash appositive). Hand repairs after the
frontier pass (11-12 precedent): paren gloss re-typed "DE (Digital Economy) Rantau",
sentence splitting → Flesch 52.8 PASS; four multi-citation sentences cut to one tag each.
**gate: 8/8 PASS** (accessibility, shape, critic, headline, sources, review_audit, voice,
publish_gate). Lesson recorded via learn.py (pitfall: paren-gloss form).

PERSISTED same run: `published/2026-12-10_malaysia-digital-nomad-visa-4-years.md` (kind news);
Supabase row a5b651ff-3de3-4bd1-ae45-f9c5105cdff3 (read back); WordPress post **2162**,
status publish, giniloh.com, vertical term 30, kind tag 43 "news", category 4 Money & Wealth;
internal links: inline `/calculators/expat-evaluator/` + generated Related block
(hungary-kills-golden-visa-portugal-bought-the-queue, same site, overlap "december visa");
sitemap refreshed; auto-deploy pushed.
Illustration: editorial_macro on flux-2/pro (5 credits, task 89dc5dfd…, 2400×1350, cue "the
income floor jumps 50%"), picture-desk confidence 0.85; media **2164** uploaded and set as
featured_media on post 2162; Supabase metadata re-synced via sync_articles.py; second git
push to trigger a rebuild after the metadata sync.
Reader surface https://giniloh.com/malaysia-digital-nomad-visa-4-years/ → 200 with correct
title and body; og:image still served default-share-image.png at last probe (build lag /
front reads at build time — same cached behaviour recorded 2026-11-12; metadata is present in
Supabase and the CMS, so the next build should carry it).

`run_pipeline.py finish` exit 1 = pre-existing 2026-12-06 drafts missing section markers
(same grandfathered failure noted on the 2026-12-10 home_ops run). No social distribution
(LinkedIn/Reddit removed 2026-10-06).
