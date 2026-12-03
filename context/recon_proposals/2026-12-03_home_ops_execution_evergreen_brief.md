# Evergreen Brief: home_ops_execution — 2026-12-03
**Archetype:** evergreen
**Vertical:** home_ops_execution
**Persona:** pro_homeowner
**Decision the reader is facing:** Which winter-prep tasks are actually worth doing before the first hard freeze — and which interval rules (hose age, faucet vintage, away setpoint) decide whether the house takes a $17,240-class water claim.
**Durability:** The claim statistics are Verisk/ISO loss data published by Triple-I with a fixed 2020–2024 window (as of 2026-12-03), and the three prep rules are equipment-aging physics, not marketing: rubber gaskets and braided fittings degrade by age, frostproof sillcocks became standard construction practice around 2010, and the 55°F away-setpoint is a guidance constant both IBHS and the Red Cross print. In 12 months the window rolls but the thresholds do not change.
**De-dup:** Nearest prior artifact for this vertical in the last 180 days: `published/2026-10-06_water-leak-monitor-rate-threshold.md` — that piece argues *detection* (a flow-rate threshold that trips a shutoff while the owner sleeps); this brief argues *prevention by age-dated service* (which hoses, which faucets, which setpoint to change before the freeze arrives), a mechanism no published article carries. Checked-and-dropped: `2026-11-26_hvac-maintenance-plan-math.md` (pricing a service contract, not a freeze-prep runbook); the lien/bond/owner-builder contract pieces (2026-10-08, 10-15, 11-12) are a different beat.
**Thesis:** Winter water damage is an age problem, not a luck problem: water damage and freezing runs 1.42 claims per 100 insured house-years at a $17,240 average severity — about one in 70 insured homes — and the three checks that map to it are all dated, not discretionary: replace supply hoses past ten years, assume the sillcocks on a pre-2010 house are not frostproof, and never let an away-from-home setpoint fall below 55°F.

**Lead:** Founder-voice §3, "The Enterprise Home Ops Playbook" (context/growth_os/founder-voice.md line 183: standardized, climate-zone-specific preventative maintenance runbooks that eliminate emergency failures) — the runbook angle is the one primary_angle the corpus has never treated, and the evidence is insurance loss data plus two industry bodies' winter-prep guidance. Customer-truth anecdote 2 (the ignored $150 condensate line that became a $16,800 claim) supplies the failure story. Persona fit: pro_homeowner wants "TCO depreciation math, local-first reliability, friction reduction" — the runbook is a maintenance TCO schedule with claim-severity dollars as the cost of skipping it. Not a news sweep: no 30-day window, no virality Judge, no synthesize_topics seed.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Triple-I (Insurance Information Institute), Facts + Statistics: Homeowners and renters insurance (Verisk data, 2020–2024) | https://www.iii.org/fact-statistic/facts-statistics-homeowners-and-renters-insurance | 2026-12-03 | Water damage and freezing: claim frequency 1.42 per 100 house-years, severity $17,240 (weighted average 2020–2024); "About one in 70 insured homes has a property damage claim caused by water damage or freezing"; 22.2 percent of 2024 losses incurred | measured |
| 2 | IBHS (Insurance Institute for Business & Home Safety), Winter Weather Ready guide news release | https://ibhs.org/ibhs-news-releases/ibhs-winter-weather-ready-guide-provides-easy-to-do-actions-to-help-prevent-property-damage-from-colder-temperatures | 2026-12-03 | Keep a home "at least 55°F to keep pipes from freezing, even when no one is home"; change washing-machine and dishwasher supply hoses "more than 10 years old"; "Homes built before 2010 typically don't" have frostproof outdoor faucets | vendor claim |
| 3 | American Red Cross, Preventing & Thawing Frozen Pipes | https://www.redcross.org/get-help/how-to-prepare-for-emergencies/types-of-emergencies/winter-storm/frozen-pipes.html | 2026-12-03 | "If you will be going away during cold weather, leave the heat on in your home, set to a temperature no lower than 55° F" | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The winter water-loss runbook: hose age, faucet vintage and the 55°F setpoint (this brief) | 9 | 9 | 8 | 9 | 8.8 | **winner** — three hosts, every figure fetched inside its operative sentence, every rule carries a number |
| Water heater age triage: the 10.7-year average failure, 69 percent leak/burst, $4,444 average claim (IBHS 2007 via PNNL-22921) | 9 | 9 | 4 | 8 | 7.7 | dropped — the load-bearing figures live only in the PNNL-22921 PDF, which the verifier cannot read (returned 0 characters); no HTML primary carries them |
| Foundation crack triage: cosmetic settlement vs active deflection | 8 | 9 | 5 | 6 | 7.2 | dropped 2026-10-29 (no fetchable primary threshold) and since published under `home_diagnostics_tech` (2026-11-21) — mechanism already argued in the corpus |
| Water hammer / air-chamber triage | 8 | 9 | 4 | 8 | 7.2 | dropped — arrestor code articles sit behind paywalled code portals (2026-10-29 verdict, re-checked) |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:c872d7b6e2" dedup="matched a prior artifact: 2026-10-06_water-leak-monitor-rate" window_days=180 checked_at=2026-12-03T19:05:36+00:00 -->
<!-- evergreen-gate:end -->
