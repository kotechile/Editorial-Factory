# Evergreen Brief: home_equity_tco — 2026-12-07
**Archetype:** evergreen
**Vertical:** home_equity_tco
**Persona:** pro_homeowner
**Decision the reader is facing:** A homeowner funding a capital improvement on the house must pick the instrument — cash, a HELOC, or a cash-out refinance priced against a 7.21% 30-year fixed — and settle what the borrowing actually costs after the draw period, the variable-rate reset, and the tax gate; the decision bites at contractor-deposit time, and again at the draw-period close when the amortized repayment begins.
**Durability:** The structural facts are statute and regulation, not a rate card: 26 USC § 163(h) and Pub 936's deductibility gate are as of the 2026 tax law (the $750,000/$375,000 acquisition-debt band post-2017), 12 CFR § 1026.40's home-equity-plan disclosure duties (draw and repayment periods, the $10,000 repayment example, three business days to deliver, the variable-rate historical example) are as of the eCFR's 12/03/2026 currency, and the fixed-rate anchor is as of the PMMS print of December 3, 2026 — all still correct in 12 months.
**De-dup:** `2026-10-03_heloc-at-8-vs-battery-that-earns` priced a HELOC at ~8% as one input to an asset-allocation call (finance remodels vs cash-funded battery); `2026-11-09_your-equity-stuck-at-7-18` argued which homeowners can reach equity without a rate penalty. Neither settled the instrument itself: this piece is about what a HELOC contract does regardless of the rate — interest-only draw period, index-linked variable rate, and the §163(h) tax gate — so it differs from both.
**Thesis:** A HELOC is a rate structure, not cheap money — a plan whose payment terms must disclose a draw period and a repayment period, whose rate is index-linked and repriceable, and whose interest is deductible only when the borrowed funds are used to buy, build, or substantially improve the home that secures the loan — so the capital rule is arithmetic: cash prices the project, the line prices the timing, and the 7.21% 30-year fixed sets the spread you must beat before borrowing against the house is worth it at all.

**Lead:** The vertical's own `primary_angles` list "heloc vs cash capex home capital allocations" — the one angle in `context/verticals.json` no prior evergreen for this vertical has covered; the persona's `wants` ("TCO depreciation math… financially literate") name exactly the instrument-structure decision this settles.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Freddie Mac, Primary Mortgage Market Survey | https://www.freddiemac.com/pmms | 2026-12-07 | 7.21% — the 30-year fixed-rate mortgage averaged 7.21% as of December 3, 2026 | measured |
| 2 | IRS, Publication 936 (Home Mortgage Interest Deduction) | https://www.irs.gov/publications/p936 | 2026-12-07 | $750,000 ($375,000 if married filing separately) — you can deduct home mortgage interest on the first $750,000 of indebtedness; and (same page, verbatim): "Interest on home equity loans and lines of credit are deductible only if the borrowed funds are used to buy, build, or substantially improve the taxpayer's home that secures the loan" | measured |
| 3 | Cornell LII, 26 U.S.C. § 163(h) | https://law.cornell.edu/uscode/text/26/163 | 2026-12-07 | $750,000 ($375,000 — for taxable years beginning after December 15, 2017, the limitation on acquisition indebtedness is applied by substituting "$750,000 ($375,000" for "$1,000,000 ($500,000)" | measured |
| 4 | eCFR, 12 CFR § 1026.40 (Home equity plans, Reg Z) | https://www.ecfr.gov/current/title-12/section-1026.40 | 2026-12-07 | $10,000 — the plan disclosures must include an example based on a $10,000 outstanding balance and a recent annual percentage rate showing the minimum periodic payment, any balloon payment, and the time it would take to repay; the same section requires disclosure of "(i) The length of the draw period and any repayment period" and, as of the section's own text, a creditor must disclose the earliest date a maximum rate may be imposed | measured |
| 5 | eCFR, 12 CFR § 1026.40 (Home equity plans, Reg Z) | https://www.ecfr.gov/current/title-12/section-1026.40 | 2026-12-07 | three business days — the disclosures and the brochure may be delivered or placed in the mail not later than three business days following receipt of a consumer's application, and no fee may be imposed until three business days after the consumer receives them | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| HELOC vs cash vs cash-out refi: the instrument structure decides, not the rate | 9 | 9 | 8 | 8 | 8.6 | **winner** |
| Cash-out refinance reset math (new-loan rate on the whole balance vs project cost) | 8 | 7 | 6 | 7 | 7.1 | dropped — needs a full second rate dataset the verifier can't fetch |
| HELOC closing-cost comparison across lenders | 6 | 6 | 4 | 6 | 5.4 | dropped — lender pages are unreachable to the verifier; would rest on vendor claims |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=5 fetched=5 sources=4 hosts=4 decision="sha1:74bd744e25" dedup="matched a prior artifact: 2026-10-03_heloc-at-8-vs-battery-t" window_days=180 checked_at=2026-12-07T18:34:39+00:00 -->
<!-- evergreen-gate:end -->
