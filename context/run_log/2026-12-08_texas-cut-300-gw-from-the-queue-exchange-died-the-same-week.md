# Run log: nhil_infrastructure_ops news run — 2026-12-08

**Slug:** texas-cut-300-gw-from-the-queue-exchange-died-the-same-week
**Gate:** `generation_gate.py --mode news` → ON (supabase control, file vertical).

## Derivation
- Sweep (9 queries: web_search date-agnostic fallbacks ×7, HN Algolia by-date, host_probe): 4 in-window signals written to `context/recon_proposals/2026-12-08_nhil_infrastructure_ops_signals.md`.
- `synthesize_topics.py --seed`: `rows=4 candidates=0` (no ≥2-token collision in the token layer). Legitimate zero; the Judge asserted pair **#2 ⨂ #4** per §2.5 manually: Oncor's 293-GW data-center queue (2026-11-05, 8.8× the 33.3-GW record peak) ⨂ Microsoft's own Exchange Online RCA (2026-11-16, quoted verbatim in the NANOG archive) — both failures are queues of demand recorded faster than anything can verify them. Scored E=8.4 A=8.5 S=8.2 → 8.4 ≥ 8.
- Verification: all figures fetched and matched at source — DatacenterFeed relaying Oncor Q3 (795 requests, 293 GW, $6.0B/$2.0B collateral, 45/24/21 GW Batch Zero), Latitude Media primary (66.4 GW kept, >300 GW cut, ~170 GW waiting, Dec 10 filings), seclists NANOG thread (Microsoft preliminary RCA verbatim, EX1550543/MO1550821).
- Review: HELD twice (Flesch 40.9 → 49.7 → accepted on attempt after prose re-cut: undefined acronyms dropped — ERCOT → "the Texas grid operator", NANOG → "an operator list", GW/MW glossed parenthetically, first use only; the auto-rewrite kept making prose worse until the draft passed the critic on its own: final Flesch 54.6, rhythm health 0.939).
- Gate battery: all pass after shape fixes (inline internal link /agent-loop-bound-not-a-budget/ added; section markers restored; two-queue table added for the critic's matrix rule).

## Publish
- First `publish.py` push: **held as CMS draft** — the title_gate auto-rewrite had adopted a 16-word keyword-led title (73/100).
- Fix: frontmatter title re-cut to "Data Center Interconnection Queue: 300 GW Cut, Not Built" (100/100); `wp_draft.py --slug` upserted post 2006 → **published live** (verified: title, 162-char excerpt, vertical term 38, kind tag 43, featured media 2005).
- Supabase row 789c185f-0edc-4ed1-b14e-a39cee653a09; sitemap refreshed; committed & pushed for front rebuild.
- Known gap: **0 internal links** in the CMS body — internal_links.py found no qualifying same-site page; the section is absent rather than filled (per rule 12).
- Reader-front title lag: the front (aichieve.net) still served the old 16-word title for several minutes after the CMS push; rebuild triggered via git push, re-check pending.

## Lesson
recorded via `scripts/learn.py` (pitfall): title_gate auto-rewrite can worsen a draft's title and hold the push; re-cut the frontmatter title yourself and upsert.
- FOLLOW-UP 11:5x UTC: Supabase row title was still the old 16-word one (sync_articles.py timed out before reaching this file; wp_draft writes metadata only). Row title patched directly via PostgREST to "Data Center Interconnection Queue: 300 GW Cut, Not Built" (verified by read-back). The reader front (aichieve.net static build) still served the old title at run end — rebuild pending; re-check on the next run and confirm the live page + sitemap show the re-cut title before any other push on this front.
