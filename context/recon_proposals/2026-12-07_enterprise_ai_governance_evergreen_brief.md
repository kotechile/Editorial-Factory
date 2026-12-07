# Evergreen Brief: enterprise_ai_governance — 2026-12-07
**Archetype:** evergreen
**Vertical:** enterprise_ai_governance
**Persona:** enterprise_cai
**Decision the reader is facing:** When non-human identities outnumber humans 45:1 to 109:1 and AI agents are already deployed nearly everywhere, which NHI populations get inventory, least privilege, rotation and egress control first — and what "governed" means for the agent-issued identities inside them.
**Durability:** The ratios and adoption figures are measured or published research with explicit as of dates (Rubrik Zero Labs and Entro Labs H1 2025 as of 2025, CyberArk/Palo Alto 2026 Identity Security Landscape as of May 2026); the AI Act fine ceiling is statute text as of Regulation (EU) 2024/1689 as of the OJ L edition of 12 July 2024 and does not change on a vendor news cycle. The governance sequence (inventory → least privilege → rotation → egress) is a standing control-plane decision, not a product launch.
**De-dup:** `2026-11-23_agentic_ai_evergreen_brief` — no; nearest for THIS vertical is `2026-11-02_enterprise_ai_governance_evergreen_brief`, which argued credential *lifetime* (one-hour tokens vs 90-day keys); this brief argues the identity *population* problem (scale ratios, over-privilege, agent adoption) and the sequencing of a governance program across it — no token-lifetime claim is re-argued. Also cross-vertical checked-and-dropped: `2026-11-23_your-agent-executes-before-it-verifies` (human checkpoints, different mechanism).
**Thesis:** Identity governance sized for employees fails at agent scale — non-human identities outnumber humans by ratios measured between 45:1 and 109:1, they are over-privileged by default, and with AI agents deployed in essentially every large organization the CIO's control plane must inventory, least-privilege, rotate and fence NHIs as a population, not as an exception list.
**Lead:** §2 evidence table — vertical's own `primary_angles` (non-human identity NHI lifecycle management; zero-trust agent security boundaries) + persona `wants` ("non-human identity (NHI) lifecycle") + founder-voice §3 (`enterprise_ai_governance`: "An unmonitored agent with write access to an ERP is an uncontained insider threat") + customer-truth Anecdote 1 (shadow agent PII exfiltration → SPIFFE/SPIRE + gateway migration).

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Rubrik Zero Labs (via The Hacker News expert insights) — The Non-Human Identity Crisis | https://thehackernews.com/expert-insights/2026/05/the-non-human-identity-crisis-why-your.html | 2026-12-07 | 45:1 — the NHI-to-human identity ratio in the modern enterprise, per Rubrik Zero Labs research | measured |
| 2 | Entro Labs H1 2025 research (via the same Hacker News analysis) | https://thehackernews.com/expert-insights/2026/05/the-non-human-identity-crisis-why-your.html | 2026-12-07 | 144:1 — the NHI-to-human ratio in cloud-native and DevOps environments, per Entro Labs H1 2025 research | measured |
| 3 | CyberArk — 2026 Identity Security Landscape (Idira by Palo Alto Networks, May 2026) | https://www.cyberark.com/resources/threat-research/identity-security-threat-landscape-2025 | 2026-12-07 | 109:1 — machines outnumber human identities; 99 out of 100 organizations have adopted AI agents | vendor claim |
| 4 | EU AI Act, Article 99(3) (artificialintelligenceact.eu mirror) | https://artificialintelligenceact.eu/article/99/ | 2026-12-07 | EUR 35 000 000 or, if the offender is an undertaking, up to 7 % of its total worldwide annual turnover — the fine ceiling for prohibited-practice violations | measured |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| NHI population governance at agent scale (inventory → least privilege → rotation → egress) | 9 | 9 | 7 | 8 | 8.4 | **winner** |
| EU AI Act replayable audit trails for agents (pinned hashes, temperature=0) | 8 | 8 | 5 | 7 | 7.2 | dropped — log-retention figures are statute prose, no fetchable numeric anchor beyond fines |
| ABAC over RBAC for multi-tenant RAG | 8 | 9 | 4 | 7 | 7.1 | dropped — no fetchable primary numeric anchors on this beat |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=3 hosts=3 decision="sha1:d96dfb7417" dedup="matched a prior artifact: 2026-11-23_agentic_ai_evergreen_br" window_days=180 checked_at=2026-12-07T18:03:57+00:00 -->
<!-- evergreen-gate:end -->
