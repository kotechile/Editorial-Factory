# Verified Brief: personal_microeconomics_tinkering_tax — 2026-12-12

**Angle Type:** Synthesis · **Persona:** systems_tinkerer_pro · **Surface:** giniloh.com
**Decision the reader is facing:** Whether to keep paying for connected-home convenience, self-host for freedom, or audit which of the three currencies (rights, dollars, patch hours) each path charges.
**Thesis:** The connected home charges three currencies — rights (myQ), dollars (Link), and patch hours (self-hosting) — and the only lever is choosing which bill arrives, since terms that take effect quietly never get walked back.

| # | Source | URL | Retrieved | Figure | Measured | Class |
|---|---|---|---|---|---|---|
| 1 | myQ Terms of Service (live) | https://www.myq.com/terms-of-use-2027 | 2026-12-12 | "The myQ Offerings are licensed, not sold, to you" (§2.3) | Exact match, §2.3 | primary (myq.com) |
| 2 | myQ Terms of Service (live) | https://www.myq.com/terms-of-use-2027 | 2026-12-12 | "To become effective 1/6/27; last revised 12/10/26" | Exact match, page header | primary (myq.com) |
| 3 | myQ Terms of Service (live) | https://www.myq.com/terms-of-use-2027 | 2026-12-12 | §2.8(b) opt-in/opt-out video-AI training ("training those models") | Exact match | primary (myq.com) |
| 4 | myQ Terms of Service (live) | https://www.myq.com/terms-of-use-2027 | 2026-12-12 | Title to purchased hardware passes on delivery to carrier (§6.1) | Exact match | primary (myq.com) |
| 5 | Wayback snapshot of myQ ToS | https://web.archive.org/web/20261201181211/https://www.myq.com/terms-of-use-2027 | 2026-12-12 | "non-exclusive, worldwide, royalty-free, perpetual, irrevocable, freely sublicensable, and freely transferable" license to all Content | Exact match, §2.8(a) of snapshot | primary (web.archive.org) |
| 6 | Wayback snapshot of myQ ToS | https://web.archive.org/web/20261201181211/https://www.myq.com/terms-of-use-2027 | 2026-12-12 | "improving, training, maintaining, and developing the AI Processing Features" | Exact match, §2.8(b) of snapshot | primary (web.archive.org) |
| 7 | Trail of Bits advisory | https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/ | 2026-12-12 | Public disclosure Dec 10, 2026; arbitrary code execution when serializing untrusted data | Exact match (byline date + disclosure timeline) | primary (blog.trailofbits.com) |
| 8 | Home Assistant blog | https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/ | 2026-12-12 | 2026.12.2 released Dec 11, 2026; replaces orjson with meteorjson across HA, Supervisor, Music Assistant, ESPHome | Exact match | primary (home-assistant.io) |
| 9 | Home Assistant blog | https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/ | 2026-12-12 | Nabu Casa disabled Link remote access for 2026.12.1 and older until patched; "disruptive, especially if you are away from home" | Exact match | primary (home-assistant.io) |

## Verification rulings

- Claim A1 [VERIFIED] — "licensed, not sold" matched verbatim in §2.3 of the live myQ ToS; §6.1 concedes "risk of loss and title for such goods pass to you upon delivery to the carrier."
- Claim A2 [VERIFIED] — the withdrawn license language and the "improving, training, maintaining, and developing the AI Processing Features" purpose matched verbatim in the 2026-12-01 Wayback snapshot (§§2.8(a), 2.8(b)).
- Claim A3 [FLAGGED] — the revision itself is verified at the primary source (live ToS header: "To become effective 1/6/27; last revised 12/10/26"; §2.8(b) now an opt-in/opt-out toggle), but the Ars Technica attribution (Scharon Harding, 2026-12-11, backlash narrative, 2023 ratgdo context) is UNVERIFIED-BY-WALL (403 on a reader-openable page) — not evidence the claim is wrong.
- Claim B4 [VERIFIED] — Trail of Bits advisory dated December 10, 2026 states orjson vulnerabilities "can allow arbitrary code execution when serializing untrusted data"; disclosure timeline confirms Dec 10 public release.
- Claim B5 [VERIFIED] — HA blog (Franck Nijhof, Dec 11, 2026) confirms 2026.12.2 updates replace orjson with meteorjson across Home Assistant, Supervisor, Music Assistant, and ESPHome.
- Claim B6 [VERIFIED] — HA blog: "Nabu Casa has disabled remote access through Home Assistant Link (formerly Home Assistant Cloud) for Home Assistant 2026.12.1 and older"; Link "works as normal again" on 2026.12.2.
- Claim B7 [REMOVED] — no retrievable source: the $6.50/month / $65/year price and the 2026-12-02 Cloud→Link rename appear in neither the fetched HA security blog nor any other fetched source (the cited "release notes 2026.12" were not fetched). Delete the price figure or re-fetch the release notes before publication.
- Claim bridge1 [FLAGGED] — the collision's factual skeleton is verified at primaries (ToS last revised 12/10/26, effective 1/6/27; Trail of Bits disclosure 12/10; HA patch and Link shutdown 12/11), but the "walked back after backlash" framing rests on the Ars piece behind a 403 wall and cannot be confirmed from primaries alone.

**Discrepancies to record:**
- **Leg A:** The brief says Chamberlain revised the terms on **2026-12-11** (per Ars); the ToS page itself says **"last revised 12/10/26."** The primary source's own date is the claim of record — carry 12/10/26, noting the divergence. Also note the brief's "effective 2026-01-06" in the single-claim-to-defend is a transposition; the ToS reads **effective 1/6/27**.
- **Leg A:** The live ToS §2.8(a) grants a narrower license than the snapshot's — "non-exclusive, royalty-free, worldwide" with ownership retained by the user — confirming the revision, but the *reason* (backlash) is Ars-only and wall-blocked.
- **Leg B:** The Link price ($6.50/mo / $65/yr) and rename date (2026-12-02) must be removed from the brief or sourced to the 2026.12 release notes before the "$6.50/month subscription" framing in the hook, tension, and single-claim sections can stand. The Link shutdown itself (Claim B6) is fully verified without the price.
- **Bridge:** The synthesis stands on verified primaries for dates and mechanics; soften "walked back only because customers pushed" to attribute the backlash causality to Ars Technica as reported, pending a re-fetch.
