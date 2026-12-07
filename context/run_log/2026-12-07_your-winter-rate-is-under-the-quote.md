# Run log: home_infrastructure_lifecycle_tco — 2026-12-07 — EVERGREEN published

**Artifact:** published/2026-12-07_your-winter-rate-is-under-the-quote.md
**Live:** WP post 537 on wellroost.com (cms.wellroost.com/2026/12/07/your-winter-rate-is-under-the-quote/), Supabase 87015bee-62f1-4cb1-96a4-e5cac9af3113, featured media 536, category 4 (Energy & Efficiency), kind evergreen.

## Topic
"The 4-cent rate your heat-pump quote left out" — the MA seasonal heat-pump rate: enrollment (not equipment) is the decision that fixes winter TCO math. From the vertical's own primary angle (hvac transition TCO break-even) via the 2026-12-07 signals sweep, signal #2. De-dup: named `your-heat-pump-cuts-everyone-13` (system-wide RMI rate effect), `your-fuel-decided-your-winter-bill` (NEADA fuel split), `heat-pumps-cheaper-to-run-pricier-to-buy` — this piece is the individual household tariff.

## Evidence
Brief gate PASS 4 rows / 3 hosts:
1. theduckcurve.com — $0.02476 vs $0.06777 base distribution (M.D.P.U. 1-26-I, eff. Oct 1 2026), $71.05 / $143.70 worked examples
2. canarymedia.com — 65,000+ households, $37M+ first-winter savings, first state to require
3. greenretrofitguide.com — NG transmission 5.5→2¢, Unitil 4.2→1.5¢
mass.gov was the original anchor (403 to verifier, per host ledger) — replaced with the three above; masshvac $430 Eversource figure left out of load-bearing prose (vendor-flagged).

## Gates
- evergreen_gate PASS (marker written 19:07)
- article_reviewer: attempt 1 first run hit transient OpenRouter 400 "evergreen is not a valid model ID"; retry PASS. Frontier rewrite HELD at Flesch 44.9 → draft hand-retuned to short sentences → attempt 1 Flesch 54.3, ok, then critic held 2 defects (At-a-glance 53 words; [1][3] double citation) — both fixed by hand, critic [ok], final promoted.
- run_pipeline gate 8/8 PASS (after internal_links --apply: 3 links stamped wellroost.com; +1 inline link added for shape's inline-link rule).
- publish PASS, delivery verified on the reader front.

## Lessons
- theduckcurve.com / greenretrofitguide.com / masshvac.com are fetchable (host ledger updated).
- Transient OpenRouter 400 naming the mode ("evergreen") as a model ID: re-run the stage before debugging.
- `finish` still trips on stale 2026-12-06 mower drafts (pre-existing, unrelated).
