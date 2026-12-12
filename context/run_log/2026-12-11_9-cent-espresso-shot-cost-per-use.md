# Run log — 2026-12-11 · consumer_asset_repair_replace_tco · evergreen

**Topic:** The 9-cent espresso shot — a durable cost-per-use model for a countertop machine (capital + power + descaling, before beans).
**Persona decision:** systems_tinkerer_pro — build the cost model once, price the shot count, not the wattage.
**Sources (gate-verified, 3 hosts):** delonghi.com EC685.BK spec (1300 W), eia.gov STEO landing (18¢/kWh residential 2026), coffeeness.de EC685 review ($249 price snapshot).
**Derived:** capital 6.8¢/shot ($249 ÷ 3,650 shots), energy ~0.5¢ (1300 W × 75 s × 18.16¢), descaling ~1.6¢ (assumed ~$20 bottle / 5 cycles — reader-priced, NOT cited: retail hosts block the verifier fetch).
**Gates:** evergreen_gate PASS (3/3 verified) after two source swaps: EIA report subpage is JS-rendered ("STEO" only) → STEO landing; Amazon product page is a bot-wall → dropped Walmart row (Walmart later bot-walled the gate too, mid-run) → descaler price demoted to a labeled assumption.
**Draft:** story_drafter held at Flesch 48.5 (<50 floor) + figure-load warning; hand-split long sentences and de-densified figures → Flesch 54.6, accessibility PASS. Frontier review ACCEPTED attempt 1 (health 0.38→0.45, Flesch 54.7).
**Gate battery:** all 8 gates pass. **Publish:** WP post 2188 LIVE on giniloh.com (media 2187, category 2 "Major Purchases & Assets"), Supabase row 9113d2d9, sitemap refreshed, auto-deploy pushed. 0 internal links (none qualified — stated gap per rule 12).
**Lessons:** recorded pitfall on source fetch (Amazon bot-wall, EIA JS subpage) via learn.py.
