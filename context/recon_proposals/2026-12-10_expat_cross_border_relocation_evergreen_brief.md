# Evergreen Brief: expat_cross_border_relocation — 2026-12-10
**Archetype:** evergreen
**Vertical:** expat_cross_border_relocation
**Persona:** cross_border_expat
**Decision the reader is facing:** Two countries' domestic law both claim me as a tax resident this year — which country taxes me, what do I file to claim the treaty answer, and what does it cost if I file nothing?
**Durability:** The treaty tie-breaker cascade (permanent home → centre of vital interests → habitual abode → nationality) is fixed convention text (2001 US/UK convention Art 4(4) still in force), Reg. §301.7701(b)-7 and the $1,000 Form 8833 penalty are standing U.S. law; still correct in 12 months. Figures as of 2026-12-03 verification (IR Pub 519 current edition).
**De-dup:** Nearest prior artifacts this vertical: published 2026-11-12_move-abroad-still-a-resident-546-days (substantial-presence day count, not the treaty cascade or Form 8833) and the 2026-12-03 run of THIS brief (gate-passed, blocked at review). Cross-vertical grep for "tie-breaker" / "form 8833": no published artifact argues the mechanism. Differs from 546-days by answering "which country wins" instead of "am I still a resident".
**Thesis:** Dual residency is not an edge case — a green-card holder who moved, a substantial-presence arrival keeping a home abroad, or a host-country statutory resident with a U.S. home trips it — and the treaty tie-breaker is a fixed four-test cascade that stops at the first test with a single answer, picks one treaty residence, flips you to nonresident for U.S. tax computation while leaving filing, FBAR and §877A exposure untouched, and the price of the claim is Form 8833 or $1,000 per failure.

**Lead:** Evidence from the vertical's own primary_angles ("bilateral tax treaties", "the true cost of dual-jurisdiction compliance") and the persona want "bilateral tax treaties"; figures from IRS Publication 519, the Form 8833 page and the US/UK tie-breaker commentary verified 2026-12-03.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | IRS Publication 519 (U.S. Tax Guide for Aliens) | https://www.irs.gov/publications/p519 | 2026-12-03 | Dual-resident taxpayer defined; treaty tiebreaker resolves conflicting claims; treaty residence = nonresident alien for U.S. tax computation; "you may be subject to a penalty of $1,000 for each failure"; §877A trigger | measured |
| 2 | IRS About Form 8833 | https://www.irs.gov/forms-pubs/about-form-8833 | 2026-12-03 | "Dual-resident taxpayers use this form to make the treaty-based return position disclosure required by Regulations section 301." | measured |
| 3 | US/UK Cross-Border Tax commentary on tie-breaker rule | https://www.usukcrossbordertax.com/blog/tie-breaker-rule-tax-residency-treaty | 2026-12-03 | Four tests in fixed order — permanent home, centre of vital interests, habitual abode, nationality — remaining deadlock to competent authorities | vendor claim (secondary commentary quoting convention language) |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Treaty tie-breaker cascade + Form 8833 disclosure ($1,000 per failure) | 9 | 9 | 9 | 8 | 8.8 | **winner** — all four anchors fetched & verified 2026-12-03 |
| FEIE vs FTC optimization ($137,300 2027 cap) | 9 | 8 | 6 | 8 | 7.8 | dropped — §911 retread (refused 2026-11-12; three §911 pieces in five weeks) |
| Healthcare quality vs cost-of-living trade-off | 7 | 8 | 5 | 6 | 6.5 | dropped — anchors are vendor indexes, thin primary data |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=2 decision="sha1:8e2eaf22df" dedup="matched a prior artifact: published" window_days=180 checked_at=2026-12-10T19:31:05+00:00 -->
<!-- evergreen-gate:end -->
