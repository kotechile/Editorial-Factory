# Evergreen Brief — Pilot-to-Production Graveyard: A PoC Audit Scorecard

**Vertical:** enterprise_ai_finops
**Persona:** enterprise_cai
**Decision the reader is facing:** Which of our generative-AI proofs of concept deserve the budget to reach production this quarter, and which should be killed at review — the decision bites at every quarterly funding gate when pilots demand production hardening, security review and run cost.
**Durability:** Pilot attrition is structural, not a 2025 news cycle: the S&P Global abandonment share (42% of firms scrapping most AI initiatives in 2025, vs 17% in 2024, and an average 46% of PoCs killed before production) is a survey baseline that shifts annually at most, and the MIT NANDA finding that integration — not model quality — is the binding constraint stays true while enterprises still wrap models in legacy workflows. Figures are stated *as of* their survey dates (S&P Global Voice of the Enterprise 2025; MIT NANDA State of AI in Business, published August 2025).
**De-dup:** Nearest prior artifact is 2026-12-03 "AI FinOps: 98% Meter AI. What About the Value" (value-metering gap) and 2026-12-10 "AI Model Pricing Now Comes With an Expiry Date" (pricing mechanics) — neither covers the PoC audit/kill decision; this piece gives the persona a scorecard for that decision.
**Thesis:** Most AI pilots die between demo and production for boring, knowable-in-advance reasons — so score every PoC on four pre-build controls (one measurable outcome, one clean dataset, guardrails, a budget ceiling) and kill the ones that fail before they consume the production budget.

**Lead:** The vertical's own primary angle "pilot-to-production graveyard and PoC audit scorecards", cross-checked against the persona's want for defensible kill/scale decisions and S&P Global's 2025 abandonment data.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Fortune — "MIT report: 95% of generative AI pilots at companies are failing" | https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo | 2026-12-10 | 95% of enterprise generative-AI pilots deliver no measurable P&L impact; method: 150 executive interviews, 350-employee survey, 300 public AI deployments (MIT NANDA) | measured |
| 2 | Fortune — "An MIT report that 95% of AI pilots fail spooked investors…" | https://fortune.com/2025/08/21/an-mit-report-that-95-of-ai-pilots-fail-spooked-investors-but-the-reason-why-those-pilots-failed-is-what-should-make-the-c-suite-anxious | 2026-12-10 | Purchased AI tools succeeded 67% of the time while internal builds succeeded about one-third as often | measured |
| 3 | CloudServus — "Why Did 42% of Companies Abandon the Majority of Their AI Initiatives in 2025?" (carrier for S&P Global Market Intelligence, Voice of the Enterprise, n=1,006) | https://www.cloudservus.com/blog/why-did-42-of-companies-abandon-the-majority-of-their-ai-initiatives-in-2025 | 2026-12-10 | 42% of companies abandoned most AI initiatives in 2025, up from 17% in 2024; average organization scrapped 46% of AI projects between PoC and broad adoption; top obstacles: data privacy, security risk, cost | measured (survey) |
| 4 | AI Enablement Academy — "Why did 42% of companies abandon their AI projects in 2025?" (carrier for S&P Global 2025) | https://aienablement.academy/insights/ai-project-abandonment | 2026-12-10 | Share of orgs reporting positive AI impact fell on every objective: revenue growth 81%→76%, cost management 79%→74%, risk management 74%→70% | measured (survey) |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Pilot-to-production graveyard: PoC audit scorecard | 9 | 9 | 9 | 9 | 9.0 | **winner** |
| CRW cost-per-resolved-work-unit benchmarks | 8 | 7 | 6 | 7 | 7.0 | dropped — benchmark numbers are vendor-dependent and weakly sourced |
| HITL labor overhead amortization | 7 | 8 | 5 | 6 | 6.5 | dropped — no verified primary figure found |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=3 decision="sha1:7a469aad8c" dedup="matched a prior artifact: 2026-12-03" window_days=180 checked_at=2026-12-10T18:00:52+00:00 -->
<!-- evergreen-gate:end -->
