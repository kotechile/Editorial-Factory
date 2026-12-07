# Run log: home_equity_tco news — 2026-12-07 — HELD at review

- STEP 0 gate: OK (news mode on).
- Radar: 7 signals ≥60 (window 2026-11-07→12-07); MCP `home_lifestyle_intel` + web fan-out.
- Synthesis seeder: `rows=7 candidates=0` (legitimate); Judge asserted Pair A anyway:
  25C credit ended 2025-12-31 (IRS) ⨂ BNEF 2026 battery price rise +5% to $117/kWh
  (published 2026-12-01/02; storage racks +23% to $89/kWh). Judge composite 9.0 (E9/A9/S9),
  beats best single-signal (~6.9) → synthesis selected. HEEHRA waitlist (2026-02-24/07-17),
  rates (7.21%/7.07% FRED Dec 3) verified; all claims primary-sourced.
- Draft: `2026-12-07_battery-payback-math-expired-2026_draft.md`, Flesch 61.8 locally, all
  five markers, first-person in all three interpreting sections, filler ~1.2/1k.
- **BLOCKER:** `article_reviewer.py` frontier rewrite HELD across ~8 attempts (3 runs single
  attempt, one 2-attempt, one 3-attempt run). Converged to 1-3 hard fails per attempt, all
  rewriter behavior: (1) erases the I/my sentences the observer-cue regex needs; (2) recasts the
  "(HEEHRA — …)" parenthetical into a comma appositive the accessibility gate rejects; (3)
  sometimes re-adds filler adverbs → density regression blocks acceptance even when hard=0.
  Latest full run: attempt2 audit re-run by hand = hard 0, but filler 1.2→2.17 regression.
- Lesson recorded (scripts/learn.py, pitfall, home_equity_tco). Not published; no Supabase/CMS
  write; calendar carries the failure row. Re-run should start at `run_pipeline.py review`.
