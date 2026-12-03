# 30-Day Radar — enterprise_ai_finops (2026-12-03)

Window: 2026-11-03 → 2026-12-03. Sources: web sweep over vertical angles (cost per resolved work-unit / CRW economics, HITL labor overhead, prompt-prefix caching economics, pilot-to-production audit scorecards). Older signals dropped: DoiT/Sapio February 2026 survey (79% overruns, 89% mature-FinOps rate — Feb 2026, out of window), OpenAI GPT-5.6 Luna 80% cut (2026-07-30, out of window), Gartner Q3 emerging-risk survey (published 2026-11-02, one day before window start), Gemini 3.6/3.7 Flash promo doubling (already consumed by the 2026-11-26 run's "Your AI Forecast Expires December 1" — repeat risk).

## Raw signals

### S1 — Gartner merges cloud and AI cost into one evaluation category (CAIFM)
- URL: https://www.doit.com/blog/ai-cost-management (DoiT analysis of Gartner research calendar + 2026 MQ criteria; corroborated by DoiT's re:Invent 2026 buyer workshop page, https://www.doit.com/workshops/what-buyers-need-to-know-cloud-ai-cost-in-2026, "We are at re:Invent 2026, Nov 30 to Dec 4")
- Date: 2026-12-01/03 window (Gartner December 2026 Tokyo I&O conference session already titled "Magic Quadrant for Cloud and AI Financial Management Tools" — CAIFM)
- Claims (from the page itself, 2026-12-03):
  - Gartner's next Magic Quadrant is renamed from Cloud Financial Management to **Cloud and AI Financial Management (CAIFM) Tools**; a December 2026 Gartner Tokyo conference session already uses the name, tied to vendors "increasingly evaluated on more than cloud spend," including "cost management and optimization of AI workloads."
  - Evaluation criteria now center on four jobs: manage financial risk, forecast spend, increase efficiency, increase accountability — with AI/LLM spend attribution moving from nice-to-have to weighted criterion.
  - Context from same page: DoiT/Sapio Feb 2026 survey (Feb 2026 — context only, out of window): AI = mean 17.6% of total technology spend; only 15% could calculate AI ROI without significant bottlenecks.
- Angle: CRW economics / cost-tooling architecture
- Signal intensity: 85 (category-defining analyst move, acute this month, direct hit on the vertical's central angle)

### S2 — State of FinOps 2026: 98% of FinOps teams now manage AI spend (was 31% two years ago)
- URL: FinOps Foundation, State of FinOps 2026 (published December 2026; secondary coverage: https://infotechlead.com/cloud/what-is-finops-how-companies-can-cut-cloud-and-ai-costs-in-2026-98248 and https://shattered.io/finops-ai-cost-management-2026)
- Date: 2026-12 (this month)
- Claims (from coverage, 2026-12-03 — primary fetch pending):
  - 1,192 respondents representing more than $83 billion in annual cloud spend.
  - 98% of FinOps teams now manage AI spending, up from 31% two years earlier; 78% of FinOps teams now report to a CTO or CIO (+18 pts).
  - FinOps scope expanded beyond public cloud: 90% manage or plan to manage SaaS, 64% software licensing, 57% private cloud, 48% data-center spending.
  - Context: Flexera 2026 State of the Cloud — wasted IaaS/PaaS spend 29%; 76% of large enterprises spend >$5M/month on public cloud.
- Angle: cost per resolved work-unit / who owns AI cost
- Signal intensity: 88 (large-N survey published this month; the governance-ownership flip is the vertical's core beat)

### S3 — Only 33% of large enterprises met the business case for their most significant AI program
- URL: https://rackspace.com/news/hfs-research-and-rackspace-study-finds-only-one-third-of-enterprises-realize-expected-ai-value (HFS Research/Rackspace press release, 2026-11-12; secondary: https://anshar.ai/insights/the-accountability-gap-why-enterprise-ai-roi-in-2026-comes-down-to-management)
- Date: 2026-11-12
- Claims (from the page, 2026-12-03):
  - Just 33% had met or exceeded the business case for their most significant AI program; most respondents were already in production — "this is not a pilot problem."
  - The differentiator was not technology: leaders had a named owner, leadership targets tied to AI results, and one way of running AI in production.
  - Four studies released in November 2026 point the same way: only about a third of large companies say their most significant AI program met its business case.
- Angle: pilot-to-production graveyard / PoC audit scorecards
- Signal intensity: 82 (fresh large-N survey; production-economics framing; note prior "95% pilot" title is different angle but adjacent — differentiation needed)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|---|---|---|---|---|---|
| 1 | Gartner renames CFM Magic Quadrant to Cloud and AI Financial Management (CAIFM) Tools — AI-workload cost management becomes a weighted evaluation criterion | https://www.doit.com/blog/ai-cost-management | 2026-12-01..03 | Gartner Dec 2026 Tokyo I&O session already titled "Magic Quadrant for Cloud and AI Financial Management Tools"; criteria: financial risk, forecast, efficiency, accountability; DoiT re:Invent 2026 workshop (Nov 30–Dec 4) on the criteria shift | CRW economics / cost-tooling architecture | 85 |
| 2 | State of FinOps 2026: 98% of FinOps teams manage AI spend, up from 31% two years ago | FinOps Foundation (primary, pending fetch); coverage: infotechlead.com, shattered.io | 2026-12 | 1,192 respondents, >$83B annual cloud spend; 78% of FinOps teams report to CTO/CIO (+18 pts); scope expands to SaaS 90%, licensing 64%, private cloud 57%, data centers 48% | CRW economics / ownership of AI cost | 88 |
| 3 | Only 33% of large enterprises met the business case for their most significant AI program | HFS Research/Rackspace press release (502 decision-makers, ≥$100M revenue) | 2026-11-12 | 33% met/exceeded business case; respondents mostly in production ("not a pilot problem"); differentiator = named owner + leadership targets tied to AI results, not technology | pilot-to-production audit scorecards | 82 |

## Candidate Synthesis Pairs


<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=3 candidates=0 heuristic=- window=2026-11-03..2026-12-03 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

## Draft synthesis thesis (for the Judge)

**"The industry just gave AI cost its own governance category — while two-thirds of flagship AI programs never proved their business case."** S1 shows the tooling layer institutionalizing: Gartner folds AI-workload cost management into the Magic Quadrant itself (CAIFM), making token-level attribution a weighted criterion. S2 shows the people layer scaling at record speed: 98% of FinOps teams now own AI spend (1,192 teams, $83B+), with ownership moving up to CTO/CIO. S3 supplies the collision: only 33% of large enterprises met the business case for their most significant AI program — and the leaders were separated not by technology but by a named owner and targets. The emergent thesis neither source states alone: cost governance has outrun value governance — the industry can now meter and attribute AI spend down to the token while its most significant programs still cannot show the value the spend was justified by. The uncomfortable inversion from the same S3 page: measuring carefully surfaces bigger overruns. For enterprise_cai readers the takeaway is a sequencing decision: instrument cost attribution for programs that already carry a named value hypothesis, not as a substitute for one.
