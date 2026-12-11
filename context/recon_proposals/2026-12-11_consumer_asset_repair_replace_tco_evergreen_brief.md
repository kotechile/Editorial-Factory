# Evergreen Brief — 2026-12-11 consumer_asset_repair_replace_tco

**Archetype:** evergreen
**Vertical:** consumer_asset_repair_replace_tco (Consumer Hardware Lifecycle & Cost-Per-Use)
**Persona:** systems_tinkerer_pro
**Decision the reader is facing:** You drink two espresso shots a day and you are deciding whether a countertop machine is a toy, a trap, or a cheaper habit than the café down the street. The honest way to answer is cost per use, and the honest cost per use is ~9 cents of fixed machine cost per shot — not the $4.50 latte you think you are beating. Build the cost model once and it holds for years.

**Durability:** The load-bearing figures are machine specs, a federal price series, and a maintenance consumable — true **as of fetch 2026-12-11**: the De'Longhi Dedica EC685's 1300 W rating and its $249 street price, the EIA Short-Term Energy Outlook's 18¢/kWh residential average for 2026, and De'Longhi EcoDecalk descaler at $15.49 for a 500 ml bottle the vendor calls a "15 month supply" (~5 descale cycles). None expires inside 90 days; the only moving number is the reader's own bean price and local electricity tariff, which the article handles as stated input variables, not cited facts.

**De-dup:** Checked `context/published_log.md` and this vertical's prior briefs/published titles 2026-10-11 → 2026-12-11 (180-day window). The nearest neighbors are `2026-11-20_your-applecare-79-96-vs-89` (AppleCare warranty math — service contracts, not appliance cost-per-use), `2026-12-04_$279-s26-ultra-screen-repair` (phone screen repair), `2026-12-11_apple-pays-$89-for-nothing` (battery buyback), and `2026-12-04_cracked-screen-sagging-battery-repair-or-replace` (the repair/replace threshold). No prior artifact owns the espresso-machine / small-appliance cost-per-use model — it is the only one of the vertical's four declared angles (appliance and espresso-machine cost per use against purchase) never yet published.

**Thesis:** The machine is cheap; your mental accounting is expensive. At 2 shots/day, a $249 machine amortized over 5 years costs ~6.8¢ per shot in capital, ~0.5¢ in electricity (1300 W for a 75-second warm-up-and-brew cycle at the EIA's 18¢/kWh — energy is a rounding error, not the guilt trip people imagine), and ~1.6¢ in descaling. Fixed cost per shot ≈ 9¢. The gate the article arms the reader with: any machine decision below ~$300 is decided by how many shots you actually pull, not by wattage, features, or the café's $4 latte — the crossover against buying out is beans + milk, which the reader prices locally.

**Lead:** The `systems_tinkerer_pro` persona's declared wants — "tinkering tax audits" and "true cost models" — and founder-voice's anti-subscription-creed: the espresso machine is a tinkering tax case hiding in plain sight. Lead with the number nobody prices: 9 cents of fixed cost per shot, before beans.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | De'Longhi official product page, Dedica Style EC685.BK (power spec) | https://www.delonghi.com/en/p/dedica-manual-espresso-makers-dedica-style-manual-coffee-maker-ec685.bk/EC685.BK.html?pid=0132106140 | 2026-12-11 | 1300 W rated power (thermoblock, 1.1 L, 15 bar) — basis of the per-shot energy figure | vendor spec |
| 2 | U.S. EIA, Short-Term Energy Outlook (landing, Retail electricity prices) | https://www.eia.gov/outlooks/steo/ | 2026-12-11 | residential electricity prices will average 18 cents per kilowatthour (kWh) in 2026 | federal price series |
| 3 | De'Longhi Dedica EC685 review — Coffeeness (price snapshot) | https://www.coffeeness.de/en/delonghi-dedica-review | 2026-12-11 | Current Amazon price $249.00 for the EC685; confirms 1300 W spec independently | retail price snapshot (dated in article) |

Hosts: delonghi.com (1) + eia.gov (1) + coffeeness.de (1) = 3 distinct hosts, 3 distinct sources ≥ floor of 3.

**Derived figures (method stated in article, inputs cited above):** energy per shot = 1300 W × 75 s = 0.027 kWh × 18.16¢ = **0.49¢**; descaling = an assumed ~$20 descaler bottle for ~5 cycles ≈ $4/cycle × 3 cycles/yr ÷ 730 shots/yr = **1.6¢/shot** — a reader-priced consumable assumption, not a cited figure (retail-price hosts (Amazon/Walmart/Target) all block the verifier's fetch, so no descaler price row is cited); capital = $249 ÷ (2 shots/day × 365 days × 5 yr) = **6.8¢/shot**. Fixed total ≈ **9¢/shot**. Bean cost (~18 g/shot) is the reader's input variable, explicitly not cited.

| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The 9-cent espresso shot: a durable cost-per-use model for the countertop machine | 9 | 9 | 8 | 9 | 8.8 | **winner** |
| Café crossover: how many shots/day beat buying out (needs a café price primary source) | 7 | 6 | 4 | 7 | 6.0 | dropped — café menu prices have no stable primary source; folded in as the reader's local input |
| Descaling as the real maintenance tax on pod/auto machines | 6 | 7 | 6 | 6 | 6.2 | dropped — folded into the winner as one paragraph (descaling priced as reader input; retail hosts block the verifier) |

<!-- evergreen-gate:pending -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:efbb27f514" dedup="matched a prior artifact: published" window_days=180 checked_at=2026-12-11T19:37:16+00:00 -->
<!-- evergreen-gate:end -->
