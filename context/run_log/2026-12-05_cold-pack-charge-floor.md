# Run detail — 2026-12-05 outdoor_power_equipment (evergreen)

- **Article:** The Coldest Hour Costs You the Charge (`cold-pack-charge-floor`)
- **Topic lead:** vertical primary_angle "cold-weather failure modes" + persona want (gotchas). Evergreen score 8.7.
- **Gate:** evergreen_gate PASS — 3 rows, 3 hosts (manuals.toro.com, dewalt.ca, batteryuniversity.com), each figure fetched and evidenced; de-dup named `2026-11-07_your-mowers-145-minute-charge-trap` (charge-clock on mowers; this piece is charge/use temperature windows + cold capacity) and `2026-12-05_your-snow-blower-discount-expired-first` (buy-window pricing, owns the news slot).
- **Sources:** Toro SnowMaster e24 manual (charge/store 5–40°C; use to -30°C), DeWalt best-practices (40°F charging floor; permanent run-time loss), Battery University BU-502 (100% at 27°C → ~50% at -18°C).
- **Review:** 3 iterations (HELD → HELD → ACCEPT). Fixes: removed uncited lithium-plating mechanism, replaced "unpurgeable", added first-person catch, split [1][2] same-sentence citations, one-metric bullets, heading de-enumerated, inline internal link to /your-550-battery-spare-is-wrong/.
- **Publish:** WP post 526 (publish), vertical term 25, kind tag 'evergreen'; Supabase row 6f3ce03f-7915-4f14-ba1d-1e42c7c1d023; sitemap refreshed; auto-deploy triggered.
- **Note:** publish-verify reports "0 internal link(s)" because it counts only the generated Related-reading block; the CMS body carries the inline link (verified via wp-json: 6835 chars, link present).
- **Host probes:** dewalt.ca verified 200 with figures (recorded via learn.py). device.report 403 to fixed UA — do not cite it as a fetchable host. `run_pipeline finish` reports 3 FAILs, all pre-existing in other verticals' 2026-12-04/05 artifacts (home_diagnostics synthesis anchors, yard_robotics signals URL, pairing-bans draft frontmatter) — none touch this run; left for their owning verticals.
