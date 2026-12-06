# Run log — 2026-12-06 — outdoor_power_equipment (review track) — ego-snt2425-vs-ariens-compact-24

## Outcome: PUBLISHED

- Article: **"Your Two-Stage Snow Blower Trap: Gas or Battery"** (slug ego-snt2425-vs-ariens-compact-24), comparison format, ~940 words.
- WP post **529** live on wellroost.com (cms.wellroost.com), kind tag 30, vertical term 25, featured media 528 attached in the same push. Supabase row 9be1aabf-2b47-40bb-abd1-450dbbc21137. Sitemap refreshed, deploy pushed.

## Topic choice

Vertical angle "cordless versus gas: measured torque and runtime against the carburetor and stale-fuel
maintenance tax". Prior 2026-11-22 review compared three BATTERY two-stagers only; no battery-vs-gas
two-stage comparison existed in the corpus — this is the first. GSC had zero exportable opportunities
for the vertical.

## Products and verified figures (Price as of 2026-12-06)

| Row | Figure | Host | Status |
|---|---|---|---|
| EGO SNT2425 kit | $1,749.00 | mackeysgrows.com product page | verified (figure literal in static HTML) |
| Ariens Compact 24 920034 | $1,299 sale (retail $1,517 crossed out) | jtcycle.com | verified |
| EGO spec 24"/20" intake + 18-car/8" runtime claim | egopowerplus.com | verified |
| Ariens 24"(61cm), 59 tons/hour, AX 224 cc | ariens.com | verified |

4 hosts, 5 load-bearing figures. Verdict: Ariens Compact 24 for a plain large driveway ($450 less);
EGO SNT2425 only for pull-start/fume aversion or existing EGO 56V platform owners. Calculator
(/calculators/true-cost-of-ownership/) linked. No Review/AggregateRating schema; "what we did not
test" paragraph present; comparison table present.

## Gates trail

- review_gate: FAIL ×2 (Toolup 403 → swapped source; parser bug: price-table row whose note contained
  the word "price" + URL containing "/products/" re-matched the header rule → row dropped) → **PASS**.
- brief_verifier: FLAGGED Cutlers collection page (figure not in fetched text) → re-verified on
  Mackey's; arithmetic corrected 450.99→450.00.
- story_drafter: PASS after 3 internal calls (EGO/ARC acronym warnings resolved by drafter).
- article_reviewer: HELD ×2 — both rewrites converted the gate-passing parenthetical
  "EGO (the battery outdoor-tool brand)" into a comma appositive, which check_accessibility rejects.
  Resolution: took the reviewer's own second rewrite (critic-clean), restored the parenthetical form,
  named the antecedent for "this pipeline" in the closing → all 8 gates PASS (accessibility, shape,
  critic, headline, sources, review_audit, voice, publish_gate).

## Defects found this run (for learn.py)

1. **review_gate parser**: a price-table row is silently dropped when its Note cell contains the
   literal word "price" while the row URL contains "/products/" — produces a false
   "needs at least 2 products" failure on a valid 2-product table.
2. **article_reviewer vs check_accessibility contradiction**: the accessibility gate accepts a
   parenthetical brand gloss but rejects a comma appositive; the frontier reviewer systematically
   converts the former into the latter, so any brand-gated article burns its rewrites on the same
   failure class.

## Cost / attempts

2 review_gate runs, 1 brief_verifier, 1 story_drafter (3 internal calls), 2 article_reviewer runs,
1 browser probe (toolup.com Cloudflare-blocked), 1 curl price verification (mackeysgrows).
