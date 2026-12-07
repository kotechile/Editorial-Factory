# Signals: sales_order_service_level_otif — 2026-12-07
**Window:** 2026-11-07 → 2026-12-07
**Queries run:** 5 (supply_chain_intel MCP client + 4 web fan-outs)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | B2B Order Processing Benchmarks 2026 (APQC 2026 study of 200 large organizations, reported by Go Autonomous) | https://goautonomous.io/blogs/b2b-order-processing-benchmark-report-2026-2 | 2026-12-05 | Median OTIF 90% (25th pct 85%, 75th pct 95%); median perfect order 84%; 15-day fulfillment cycle; $56.24 cost to serve per $1,000 revenue; APQC names manual processes, data quality and exception handling as the main causes | OTIF benchmark gap / root-cause decomposition | 84 |
| 2 | 20 supply chain KPIs: formulas and benchmarks (Tradecloud, Tonnis de Boer) | https://www.tradecloud1.com/en/all-17-key-metrics-for-supply-chain-management-that-you-ever-need-updated | 2026-11-22 | OTIF defined per PO line: lines delivered on the agreed date in full quantity; "agree up front whether on time means requested or confirmed date, and which tolerance" — definitional drift is the named failure mode | OTIF root-cause decomposition / metric definition | 76 |
| 3 | Cycle Service Level vs Fill Rate: The Difference, With One Worked Example (Play Supply Chain) | https://www.playsupplychain.com/resources/cycle-service-level-vs-fill-rate-the-difference-with-one-worked-example | 2026-11-13 | CSL counts events, fill rate counts units: a cycle short by one unit is a full CSL failure but barely moves fill rate — companies set stock with CSL and report fill rate/OTIF to customers | Cycle service level vs fill rate gap | 74 |
| 4 | J&J Snack Foods tackles rising freight costs with leaner shipping | https://www.supplychaindive.com/news/jj-snack-foods-tackles-rising-freight-costs-with-leaner-shipping/876202/ | 2026-12-03 | 21.6% increase in distribution costs Q4 YoY (quarter ended Sept. 26, 2026), named by CEO Daniel Fachner as the primary headwind; response is leaner shipping | Cost pressure on the service-level tradeoff | 82 |
| 5 | How goods-to-person automation helps distributors increase throughput without adding space | https://www.supplychaindive.com/spons/how-goods-to-person-automation-helps-distributors-increase-throughput-witho/876017/ | 2026-12-07 | MSC Industrial Supply reported ~40% labor savings in repetitive manual picking after G2P deployment at two fulfillment centers (vendor-sponsored case study) | Touchless order rate / per-touch cost | 78 |
| 6 | The Buzz: Fighting Modern Slavery & Manifest and CSCMP Join Forces | https://supplychainnow.com/buzz-fighting-modern-slavery-manifest-cscmp-joining-forces-1669 | 2026-12-04 | CSCMP joins Manifest to push action-oriented anti-modern-slavery strategies; no quantified figure in the excerpt | Adjacent compliance signal, weak pair leg | 62 |
| 7 | STG Logistics 2027 Shipper Playbook survey (first-party research page) | https://www.stgusa.com/news-notices/the-2027-shipper-playbook-5-trends-reshaping-transportation-and-supply-chain-strategies | 2026-12-04 | 52% of 500 U.S. transportation/logistics decision-makers (companies ≥ $100M revenue, Fall 2026 survey) expect to increase the number of logistics providers they use in 2027; 77% expect T&L spending to increase | Carrier-side on-time risk into the OTIF window | 80 |

**Dating note:** All rows carry dated first-party pages inside the window. Row 1's APQC figures were published in APQC's 2026 benchmark study; the Go Autonomous write-up is the in-window secondhand record — the verification pass must confirm figures against the APQC-hosted pages or drop to friction-only status. Row 7's survey was published in October 2026; the dated record is the Dec. 4 article.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=7 candidates=0 heuristic=- window=2026-11-07..2026-12-07 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

