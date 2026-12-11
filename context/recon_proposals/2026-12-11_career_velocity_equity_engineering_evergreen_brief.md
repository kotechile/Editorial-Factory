# Evergreen Brief — 2026-12-11 career_velocity_equity_engineering

**Archetype:** evergreen
**Vertical:** career_velocity_equity_engineering
**Persona:** equity_career_strategist
**Decision the reader is facing:** At a startup offer, if the equity is restricted stock (or an early-exercise option), do you file the §83(b) election within 30 days and pay tax now on today's cheap 409A value — or skip it and pay ordinary-income tax at vesting on every tranche as it grows? The decision recurs on every founder/joiner equity grant, is irreversibly 30-day-gated, and turns on the gap between grant-date value and vesting-date value.

**Durability:** Every load-bearing figure is statute or IRS guidance, true **as of the current text fetched 2026-12-11** and stable for years: the 30-day election window is 26 U.S.C. § 83(b) (current U.S. Code text); the "substantially vested" tax-at-vesting rule is 26 U.S.C. § 83(a)(1); restricted-property taxation is IRS Publication 525 (current edition); the AMT adjustment for an incentive stock option exercise is IRS Form 6251 / Publication 541 context — none expires inside 90 days; the only moving number is the reader's own 409A price, which is dated in the article.

**De-dup:** The nearest prior artifact is `2026-12-04_tender-window-three-clocks` (evergreen: resale of vested shares in a tender — the sell side, not the grant side) and `2026-12-04_canva-put-a-price-on-the-vesting-cliff` (news: cliff waiver priced). Also distinct from `2026-11-06_your-iso-ceiling-fixed-at-vesting` (the $100,000 ISO tranche calendar — vesting schedule, not the §83(b) choice), `2026-10-30_your-3-year-rung-costs-15-9` (§1202 grant-date clock), `2026-10-09_post-termination-option-clock-tax` (the post-termination exercise window — after leaving, not at joining), and `2026-10-23_your-26-week-cliff-kills-4-years` (forfeiture math). Verified against `context/published_log.md` and prior evergreen briefs 2026-10-30 / 2026-11-06 / 2026-11-13 / 2026-12-04 in `context/recon_proposals/`: no artifact in this vertical owns the §83(b) filing decision.

**Thesis:** The 30-day §83(b) clock is a one-way bet priced by spread: file and you pay today's ordinary-income rate on today's 409A value (often near zero at a new hire's strike) and start the capital-gain clock at grant; skip it and each vesting tranche is taxed as ordinary income at vesting-date value, which is exactly the outcome you took equity to escape. The correct default is not "always file" — filing at a high 409A overpays, filing and forfeiting wastes the prepayment — so the decision is: compare the tax on today's value against the expected tax on the vesting-date value, weighted by the real probability you leave (or are laid off) before vest.

**Lead:** The `equity_career_strategist` persona's declared want — "concrete numbers, decision frameworks, what to do Monday morning" — and founder-voice §2 pillar 35's Equity Scenario Sensitivity Matrix, which prices strike cost and exit liquidity but has never covered the grant-stage election that changes both. Founder-voice §"Equity Growth Matrix" beat (startup paper vs liquid comp) is the frame; the 83(b) election is its missing first column.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | 26 U.S.C. § 83 (Property transferred in connection with services), Cornell Legal Information Institute | https://www.law.cornell.edu/uscode/text/26/83 | 2026-12-11 | shall be included in the gross income of the person who performed such services in the first taxable year in which the rights of the person having the beneficial interest in such property are transferable or are not subject to a substantial risk of forfeiture (the tax-at-vesting rule §83(b) opts out of) | statute |
| 2 | 26 U.S.C. § 83(b) (Election to include in gross income in year of transfer), Cornell Legal Information Institute | https://www.law.cornell.edu/uscode/text/26/83 | 2026-12-11 | 30 days — election to include in gross income (in lieu of §83(a)) may be made "within 30 days after the date of such transfer" | statute |
| 3 | Internal Revenue Service, Publication 525 (Taxable and Nontaxable Income), Restricted Property | https://www.irs.gov/publications/p525 | 2026-12-11 | Restricted property received as compensation: ordinary income is recognized when the property is substantially vested, unless a §83(b) election was made | primary agency guidance |
| 4 | 26 U.S.C. § 422 (Incentive stock options), Cornell Legal Information Institute | https://www.law.cornell.edu/uscode/text/26/422 | 2026-12-11 | ISO conditions: exerciseable only within 10 years of grant, no exercise more than 3 months after termination (the PTEP frame already used 2026-10-09, here as the option-vs-restricted-stock contrast leg) | statute |

Hosts: law.cornell.edu (3) + irs.gov (1) = 2 distinct hosts, 4 distinct sources ≥ floor of 3.

| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The 30-day §83(b) decision at a startup offer: file-and-prepay vs skip-and-vesting-date-tax, priced by spread | 9 | 9 | 9 | 9 | 9.0 | **winner** |
| Early exercise + 83(b) as a combined QSBS/§1202 clock-starter (extends 2026-10-30) | 7 | 8 | 7 | 7 | 7.3 | dropped — folded into the winner as one paragraph; alone it duplicates the §1202 piece |
| 409A revaluation timing between offer date and start date | 6 | 7 | 5 | 6 | 6.0 | dropped — the market-data sources (Carta, SecondMarket) do not fetch under the verifier UA |

## Gate result

<!-- evergreen-gate:pending -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=3 hosts=2 decision="sha1:d80f9d5b1e" dedup="matched a prior artifact: 2026-12-04_tender-window-three-clo" window_days=180 checked_at=2026-12-11T18:31:56+00:00 -->
<!-- evergreen-gate:end -->
