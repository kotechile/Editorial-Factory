# Evergreen Brief: concentrated_equity_portfolio_capital — 2026-12-04

**Vertical:** concentrated_equity_portfolio_capital (Concentrated Equity, RSU De-risking & Portfolio Architecture)
**Persona:** financial_architect
**Decision the reader is facing:** A $500k+ concentrated single-stock tech position (RSU-fattened, basis near price) is still appreciated enough that selling it outright means a six-figure capital-gains bill — but holding it means the next 30% drawdown erases more of their net worth than any tax saving. The reader must choose between an exchange-fund contribution (defer the gain, buy diversification) and a systematic tax-loss-harvesting sleeve (realize losses elsewhere to bleed down the gain) — or a hybrid — and must do so knowing the statutory clocks, not a broker's marketing page.
**Durability:** The mechanics are statute (IRC §721 exchange-fund non-recognition and investment-company exception, §1091 wash-sale rule, §1222 long-term holding period, §1411 net investment income tax). These are statutory text, not market data — they do not expire with a rate table or a market cycle and were true as of 2026-12-04 and years before; only the un-cited rate tables would need a refresh. Not anchored to a 30-day window by design.
**De-dup:** Searched briefs and published log for this vertical over the last 180 days: published/2026-11-13_your-collar-kills-the-long-term-clock.md (collar vs. 12-month clock) and published/2026-12-04_staggered-lockup-opens-into-correction.md (post-lockup selling) are adjacent, and the mega-backdoor Roth and vest-fallacy pieces are already run. None treats exchange funds vs. tax-loss harvesting head-to-head; no overlap.
**Thesis:** Exchange funds are the only structure that swaps concentrated single-stock risk for diversified exposure without a taxable event — but the §721(b) 7-year clock and the qualified-fund rules mean the deferral is rented, not owned, and the partnership carries other people's low-basis baggage. A tax-loss-harvesting sleeve cannot diversify the core position at all; it only manufactures offsetting losses elsewhere while the concentrated risk compounds. For a reader with both a six-figure position and taxable accounts, the honest answer is sequencing: TLH first on the surrounding portfolio, exchange fund only for the lot whose gain is big enough that the 7-year lockup costs less than the tax bill.

## Evidence (fetched live, figure matched in-source)

| # | source | url | retrieved | figure | measured |
|---|---|---|---|---|---|
| 1 | 26 U.S.C. §721 — non-recognition on contribution; subsection (b) carves out transfers that would be treated as an investment company (within the meaning of section 351), which is why exchange funds must hold illiquid assets | https://www.law.cornell.edu/uscode/text/26/721 | 2026-12-04 | 351 | verbatim statutory text must contain "section 351" |
| 2 | 26 U.S.C. §1091 — wash sale rule | https://www.law.cornell.edu/uscode/text/26/1091 | 2026-12-04 | 30-day period | verbatim statutory text must contain "30-day" |
| 3 | 26 U.S.C. §1222 — holding period for long-term capital gain | https://www.law.cornell.edu/uscode/text/26/1222 | 2026-12-04 | more than 1 year | verbatim statutory text must contain "1 year" |
| 4 | 26 U.S.C. §1411 — net investment income tax | https://www.law.cornell.edu/uscode/text/26/1411 | 2026-12-04 | 3.8 percent | verbatim statutory text must contain "3.8 percent" |
| 5 | IRS Publication 550 — wash sales | https://www.irs.gov/publications/p550 | 2026-12-04 | 30 days | publication must state the wash-sale window |
| 6 | Exchange-fund 7-year lockup: redemption or marketable-securities distributions before the period can forfeit the deferral (practitioner commentary on the §721/§737/§704(c) mechanics) — SECONDARY, flagged because the 7-year rule is scattered across statute, not stated in one section | https://www.embarkfunds.com/insights/what-is-a-section-721-contribution-strategy | 2026-12-04 | 7-year | page must contain "7-year" |

**Persona decision:** financial_architect would not run this as "product A vs product B." The decision is per-lot: which lots are far enough from the 1-year long-term line and low enough in basis to justify the 7-year lockup, and which should simply be sold once the long-term rate applies — with the TLH sleeve sized to the surrounding taxable account, not to the concentrated position.

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=6 fetched=6 sources=6 hosts=3 decision="sha1:d875112fe1" dedup="matched a prior artifact: 2026-11-13_your-collar-kills-the-l" window_days=180 checked_at=2026-12-04T17:04:21+00:00 -->
<!-- evergreen-gate:end -->
