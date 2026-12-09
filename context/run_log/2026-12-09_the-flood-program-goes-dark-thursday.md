# Run log: 2026-12-09 — property_loss_insurance_mitigation (news) — the-flood-program-goes-dark-thursday

## Derivation
- STEP 0 gate: generation_gate.py --mode news → GENERATION OK.
- MCP fan-out (home_lifestyle_intel, 10 items) returned zero on-beat items — all dropped; beat anchors came from 6 date-agnostic web sweeps (search backend `after:` operator unreliable per radar skill).
- Radar: 3 in-window rows on the NFIP authorization deadline (2026-12-11, 2 days out). NAR FAQ + floodmarkets (CRS/FEMA figures) + floodinsuranceguru (2026-12-08 dateline). Window-anchor: FEMA extension signed 2026-09-02 set the Dec 11 deadline; all rows are current statements of it.
- synthesize_topics --seed: rows=3 candidates=0 (all rows share one anchor — legitimate). Judge (§2.5) adopted single-signal framing; scored N8.5/A9.5/S8.5 = 8.8 ≥ 8. Winner written to _angle_brief.md.
- Fact-check: 8 claims verified on-page (fetched 2026-12-09): deadline 23:59 2026-12-11 + lapse 00:00 12-12; Sept-2 extension; $30.425B→$1B borrowing; 1,300 sales/day ≈ 40,000 closings/month; no new policies/renewals; in-force + 30-day grace; purchase-requirement suspended to lenders; name substitution; 30-day waiting period waived for mortgage purchases (FloodSmart via [3]). Verified brief written.
- Draft v1 held by reviewer (frontier rewrite attempt): unsupported "never failed to honor a contract" / lapse-history claims not in brief, rounded $30B, bare FEMA acronym (Flesch 43.9). Cut unsupported claims, exact figures, spelled-out agency, inline [n] citations, shorter sentences → review ACCEPTED attempt 1 of v2 (Flesch 51.4, words 1012).
- Gate: shape HOLD (no inline internal link) → added site-relative link to /your-flood-gap-has-44-days/ → gates 8/8 PASS.
- Publish: post 546 LIVE on wellroost.com CMS (status publish, kind news, category Home Cost Decisions, term 21, tag news), featured media 545, Supabase row 240ca84b-fbf0-44f8-8011-4d56949afdd4 (internal-links block of 3 stamped links written back to the row), sitemap refreshed, auto-deploy pushed.

## Cost/learning
- Reviewer consumes the verified brief as the claim ledger: anything in the draft but not the brief becomes a hard reject. Put borderline claims in the brief with attribution or leave them out.
- Flesch vocabulary trap on insurance beat: "authorization" family is the long-word cost center; "legal right to operate" carries the meaning at a lower grade level.
