# Evergreen Brief: smart_home_telemetry — 2026-12-08
**Archetype:** evergreen
**Vertical:** smart_home_telemetry
**Persona:** pro_homeowner
**Decision the reader is facing:** Which control plane to buy for a smart home — a cloud-tenant hub whose vendor runs the loop on its servers, or a local platform that runs the loop on hardware in the house. The decision bites at purchase, and again the day a vendor changes terms: the documented record is that cloud platforms die or convert to rent (Revolv's $300 hub was bricked by remote kill-switch on May 15, 2016; Wink converted ownership into a $4.99/month access fee effective May 13, 2020; Insteon shut off its cloud without warning on April 14, 2022 and left hubs unconfigurable), while the loop's location — not the radio or the app — is what determines whether your house survives the vendor.
**Durability:** This is a ledger of closed cases, not a forecast. Revolv's shutdown (May 15, 2016), Wink's subscription conversion (May 13, 2020) and Insteon's cloud outage (April 14, 2022) are settled events that do not change; Home Assistant's Apache-2.0 license and local-control tagline are the project's standing terms as of retrieval 2026-12-08 (repo at 92.8k stars). No figure cited expires within 90 days; all historical figures cited as of the original event dates, repo figures as of 2026-12-08.
**De-dup:** Nearest prior artifacts in this vertical over the last 180 days: `local-first-smart-home-cost-squeeze` (2026-10-06 — argued a *price* squeeze in one week: Pi board price rises plus a cloud rebrand; different mechanism — cost, not control-plane mortality), `your-tv-calls-10-brands-in-one-minute` (2026-11-24 — device-level egress telemetry, not the hub's control loop), `your-doorbell-wont-need-the-cloud` (device-local privacy), `water-leak-monitor-rate-threshold` / `your-leak-alert-24-hours-at-best` (water telemetry), `your-meter-bills-from-hourly-rows` (utility billing data), `home-energy-monitor-164-watts` (panel CT clamps). Corpus grep for `Revolv`, `Wink`, `Insteon`, `kill-switch`, `bricked` across `published/` and `context/recon_proposals/` returns no article arguing the control-plane-location mechanism — this is the founder's standing "Zero Cloud Fragility" pillar (founder-voice.md §3 smart_home_telemetry bullet 1) not yet argued on its own evidence.
**Thesis:** The smart home's failure mode is not a broken radio or a bad app — it is a control loop that lives on someone else's servers: Revolv's $300 hub was bricked by remote kill-switch in 2016, Wink converted ownership into a $4.99/month rent in 2020, and Insteon's cloud died without notice in 2022, so the buy decision is settled by one question — where does the automation loop run when the vendor is gone — and any hub that needs the cloud to flip a switch is rented infrastructure wearing an owned product's price tag.

**Lead:** The vertical's own `primary_angles` line 1 ("local-first home assistant vs cloud subscription fragility") and founder-voice.md §3 bullet 1 (The Local-First Imperative / Zero Cloud Fragility), grounded in the customer-truth anecdote of rebuilding on a local system after a vendor cloud changed terms. Persona wants "local-first reliability" and TCO math — the piece prices the failure mode itself (a bricked $300 hub, a $4.99/month conversion) against the local alternative. Demand corroboration only, not a gate: GSC impressions remain thin on this young site.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | The Register — "Nest kills Revolv" | https://www.theregister.com/2016/04/06/nest_kills_revolv/ | 2026-12-08 | $300 hub compensation ceiling ("may compensate owners up to $300 on a 'case-by-case basis'"); as of May 15 the product and its controller app will stop working — remote bricking of a sold, "lifetime" device | measured |
| 2 | The Register — Wink subscription | https://www.theregister.com/2020/05/11/wink_subscription | 2026-12-08 | From Wednesday, May 13, customers will be asked to pay $4.99 per month to continue accessing their devices — an owned hub converted to a monthly access fee | measured |
| 3 | TinkerTry — InsteOFF (Insteon cloud shutdown) | https://tinkertry.com/articles/insteon-turns-off-cloud-but-local-controls-still-work | 2026-12-08 | On April 14 2022, Insteon ceased all sales and service operations and shut off their cloud; many devices continue to (mostly) work using local controls — the vendor's death is survived exactly by the devices whose loop stayed in the house | measured |
| 4 | GitHub — home-assistant/core | https://github.com/home-assistant/core | 2026-12-08 | 92.8k stars; Apache-2.0 license; "Open source home automation that puts local control and privacy first" — the standing, vendor-independent local platform this ledger argues toward | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The control-plane graveyard: Revolv, Wink, Insteon vs the local loop — where the automation runs decides who owns your house | 9 | 9 | 9 | 8 | 8.8 | **winner** |
| 200A service ceiling vs smart load management | 9 | 9 | 8 | 9 | 8.8 | refused — mechanism already argued cross-vertical (`2026-10-13_panel-upgrade-80-percent-test`) |
| Panel CT clamp / 164 W always-on monitoring | 9 | 9 | 8 | 9 | 8.8 | dropped — published 2026-12-01 in this vertical |
| Water pressure logging (80 psi code ceiling) | 9 | 9 | 8 | 9 | 8.8 | dropped — published 2026-11-17 |

## Draft thesis structure (for story_draft)
- **Lead:** a $300 hub stops working on a fixed date — not a broken device, a killed one.
- **Ledger:** three closed cases, one mechanism: Revolv (kill-switch brick, May 15 2016), Wink (ownership → $4.99/month rent, May 13 2020), Insteon (silent cloud shutdown, April 14 2022; only the locally-controllable gear survived).
- **Mechanism:** where the control loop lives decides the failure mode — vendor-side loop dies with the vendor; in-house loop survives it.
- **Decision rule:** buy as if the vendor vanished tomorrow: does the switch still flip? A hub that can't pass that test is rented infrastructure at an owned-product price.
- **Takeaway:** pick the platform whose loop is in the house (Apache-2.0, runs on your hardware); treat any cloud-required automation as a subscription you haven't been billed for yet.

## Gate result

<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=3 decision="sha1:d7c3839a51" dedup="matched a prior artifact: local-first-smart-home-cost-squeez" window_days=180 checked_at=2026-12-08T19:02:05+00:00 -->
<!-- evergreen-gate:end -->
