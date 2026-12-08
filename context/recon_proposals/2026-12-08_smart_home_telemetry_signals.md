# 30-Day Radar: smart_home_telemetry — 2026-12-08
**Window:** 2026-11-08 → 2026-12-08 (UTC). Drops: Matter 1.5 (Nov 2025, out of window), Wemo shutdown (Jan 2026, out of window).

## Raw signals

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Samsung begins charging for the SmartThings cloud API | https://community.smartthings.com/t/changes-to-the-smartthings-integration-for-home-assistant-what-s-happening-and-what-you-need-to-do/311942 | 2026-11-04 (announced 2026-10-30) | API plans launched Nov 4, 2026; individual Developer Plan $4.99/mo (100k calls/mo, 10 apps); keys of app owners without a plan deactivate after Dec 15, 2026 | local-first home assistant vs cloud subscription fragility | 88 |
| 2 | Home Assistant 2026.12 "Under cover" ships | https://www.home-assistant.io/blog/2026/12/02/release-202612/ (coverage: matterhome.io, selfhostlab.io) | 2026-12-02 | Final 2026 release: Home Assistant Cloud renamed Home Assistant Link (YAML domain `cloud` unchanged); new SmartThings setup asks for a personal access token on an account with an active paid API plan; energy dashboard measures battery storage instead of estimating; ZHA "network state" page flags poorly connected devices; 15 new core integrations | local-first home assistant vs cloud subscription fragility | 85 |
| 3 | Global solar installations drop for the first time in a decade | https://www.canarymedia.com/articles/solar/global-solar-growth-slumped | 2026-12-08 | BloombergNEF forecasts 2026 global solar installs ~15% below 2025 — first annual decline after ten record years | panel-level CT clamp energy monitoring | 75 |

## Cross-signal synthesis clustering

### Pair A — Cost/Driver ⨂ Operational Shift
Signal 1 ⨂ Signal 2: Samsung puts a $4.99/month toll on the last cloud pipe into Home Assistant (Dec 15 cutoff) in the same week Home Assistant ships the release that formalizes it — the token-based paid setup — while doubling down on local-first tooling (battery-honest energy dashboard, ZHA mesh diagnostics). Thesis: the smart home's rent is now billed per integration, and 2026.12 is both the bill's delivery mechanism and the escape hatch. Grounding: primary = SmartThings community announcements (Oct 30 / Nov 4) + Home Assistant release notes.

### Pair B — Cost/Driver ⨂ Contrarian tailwind
Signal 3 ⨂ Signal 2: the first global solar downturn in ten years arrives exactly when Home Assistant's energy dashboard stops estimating battery flows and starts metering them — homeowners can no longer assume panels pay for themselves and must measure at panel level instead. Weaker pair (Signal 3 is macro, not home-scoped); hold for the Judge.

## Recommended primary pair: A
Intensity of both legs ≥ 85; each leg has a dated primary source. Novelty × Authority × Shareability judged below by the Judge.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=3 candidates=0 heuristic=- window=2026-11-08..2026-12-08 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->
