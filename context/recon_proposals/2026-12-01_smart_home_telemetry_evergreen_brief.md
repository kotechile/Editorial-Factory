# Evergreen Brief: smart_home_telemetry — 2026-12-01
**Archetype:** evergreen
**Vertical:** smart_home_telemetry
**Persona:** pro_homeowner
**Decision the reader is facing:** Whether to install a CT-clamp whole-home energy monitor in the panel — and, having decided to, whether to buy one that phones home through a vendor cloud or one whose telemetry stays inside the house. The measured prize is the always-on load: NRDC found the average household carries 164 watts of always-on draw across 65 devices, worth about $165/year at the national average rate — load you cannot fix until the panel can show it to you. The trap is that the most popular clamp-on monitor (Emporia Vue) has no local API at all: "all data flows through the Emporia cloud," at 2.6–30.2 MB/day of outbound telemetry, so the instrument you buy to make your house legible to yourself first makes it legible to a third party.
**Durability:** The NRDC findings are standing measurement results from utility smart-meter data (70,000 homes) and a 10-home in-home audit, unchanged since the study's release and accurate as written today; the DOE/FEMP page describes the standing IEC 62301 measurement standard, last updated May 14, 2026; the Emporia figures are the vendor's own current help-center specification. All figures cited as of retrieval 2026-12-01. No figure expires within 90 days.
**De-dup:** Nearest prior artifacts in this vertical over the last 180 days: `your-meter-bills-from-hourly-rows` (utility interval billing data, not in-panel monitoring — different mechanism, different source), `your-leak-alert-24-hours-at-best` (water leak telemetry, not electrical), `your-camera-eats-66-gb-daily` (storage sizing from camera bitrates), `your-doorbell-wont-need-the-cloud` and `your-tv-calls-10-brands-in-one-minute` (device-level cloud privacy, not panel-level energy measurement), `your-washer-100000-calls` (device call volume). Corpus-wide grep for `CT clamp`, `current transformer`, `panel-level`, `always-on watts`, `idle load` across `published/` and `context/recon_proposals/` returns no home-electrical-monitoring article. The 200A service-ceiling angle remains refused (mechanism argued in the cross-vertical `2026-10-13_panel-upgrade-80-percent-test`).
**Thesis:** The biggest unexplained line on a smart home's electric bill is not a device you can see — it is 164 watts of always-on draw across 65 devices, roughly $165 a year, invisible until you clamp the panel. The CT clamp is the cheapest diagnostic in the house; but the category's default answer (Emporia Vue) is a cloud tenant with no local API, so a local-first homeowner picks the clamp that reports inside the house, not the one that turns the panel itself into a phone-home device.
**Lead:** The vertical's own `primary_angles` ("panel-level CT clamp energy and compressor monitoring") crossed with the persona's want for local-first reliability (`context/personas.json`). Founder-voice: you cannot reason about loads you cannot see, and you cannot trust telemetry you do not host. Customer-truth: the cloud-API lockout anecdote (rebuilt on a local system after the vendor cloud changed terms) is the standing position — the same argument now applied to the energy monitor itself.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | NRDC — Home Idle Load (study page) | https://www.nrdc.org/resources/home-idle-load-devices-wasting-huge-amounts-electricity-when-not-active-use | 2026-12-01 | $19 billion a year; about $165 per U.S. household on average; smart-meter data from 70,000 northern California homes plus a detailed in-home audit of 10 Bay Area homes; always-on ≈ 23% of northern California household consumption | measured |
| 2 | NRDC — Pierre Delforge blog on the Home Idle Load study | https://www.nrdc.org/bio/pierre-delforge/always-devices-may-cost-americans-19-billion-annually-when-were-not-actively | 2026-12-01 | $19 billion / 150 billion kWh annually; every household between $165 at the national average rate and $440/year at top-tier utility rates; 50 large power plants' output | measured |
| 3 | Emporia Help Center — "How the Vue 3 Works" | https://help.emporiaenergy.com/en/articles/9084136-how-the-vue-3-works | 2026-12-01 | ~24,000 samples per second; ±2% vs utility meter (not revenue-grade); 2.6–30.2 MB per day of cloud traffic; "Local device access is not available on any Emporia Vue... no local API... all data flows through the Emporia cloud"; UL rated up to 200A | vendor |
| 4 | U.S. DOE FEMP — "Measuring Standby Power" | https://www.energy.gov/femp/measuring-standby-power | 2026-12-01 | IEC 62301 defines standby as the lowest power consumption while plugged into mains; standby power is "a significant contributor to product energy use" — the standard any clamp-based or plug-level audit is measuring against | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Panel-level CT clamp monitoring: find the 164 W always-on load, then pick a monitor that reports locally, not a cloud tenant | 9 | 9 | 8 | 9 | 8.8 | **winner** |
| 200A service ceiling vs smart load management | 9 | 9 | 8 | 9 | 8.8 | refused — cross-vertical `2026-10-13_panel-upgrade-80-percent-test` already argues the mechanism |
| Utility interval-data dispute (already published 2026-11-10) | — | — | — | — | — | published artifact, dropped |

## Draft thesis structure (for story_draft)
- **Lead:** the 164 W / $165 figure — the invisible load, measured across 70,000 meters, not a claim.
- **Mechanism:** why only a panel clamp sees it (device plug-meters miss hard-wired loads; the DOE/IEC 62301 framing for what "standby" even is).
- **Decision:** clamp the panel and audit the always-on tier first; the payback math is $165/year at stake against a one-time ~$100–$300 monitor cost — a sub-2-year payback if you recover even half the idle load.
- **The trap:** the default monitor is a cloud tenant — Emporia's own help center: no local API on any generation, 2.6–30.2 MB/day outbound, ±2% accuracy not revenue-grade. For the local-first homeowner, "does it report inside the house?" is a purchase gate, not a feature.
- **Takeaway:** clamp first, audit the always-on tier, and refuse any monitor whose data path you cannot see.

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=3 decision="sha1:dfbbb4e3ed" dedup="matched a prior artifact: your-meter-bills-from-hourly-rows" window_days=180 checked_at=2026-12-01T19:02:55+00:00 -->
<!-- evergreen-gate:end -->
