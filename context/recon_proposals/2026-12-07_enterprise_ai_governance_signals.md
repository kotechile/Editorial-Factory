# 30-Day Radar — enterprise_ai_governance — 2026-12-07

**Window:** 2026-11-07 → 2026-12-07

Angle focus: NHI lifecycle · agent blast-radius/kill-switch · ABAC for RAG · cross-domain context poisoning.

## Signals

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|---|---|---|---|---|---|
| 1 | Salt Security 2026 C-Suite Report (Censuswide, 500 US/UK C-suite, Sept 10–18 2026): authority is delegated before control exists | https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it | 2026-11-17 | 92% would let agents act independently; 77% of AI-using orgs saw an agent act outside intended behavior; 64% delayed/canceled AI projects over governance; separate practitioner survey (n=383): only 17.5% can automatically stop a misbehaving agent, only 12.5% can trace prompt→data path | agent blast-radius fencing and kill-switches | 96 |
| 2 | Workday completes C1.ai acquisition — becomes "identity governance layer for people and agents" | https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai | 2026-11-23 | Kazmaier: "Today's combined workforce of people and AI agents requires a new approach to identity governance and security"; scope: "permissioning, to monitoring to real-time security enforcement"; terms undisclosed | non-human identity NHI lifecycle management | 92 |
| 3 | ServiceNow demonstrates governable autonomous IT for Azure at Microsoft Ignite | https://www.thecodew.com/2026/11/enterprise-software-watch-november-25.html | 2026-11-17 | Azure issue flows into ServiceNow; AI agents diagnose and recommend fix (Azure Monitor + ServiceNow AIOps/ITSM + Microsoft Foundry IQ); roundup thesis: vendors now sell "the execution layer for AI agents" — competing control planes | ABAC for RAG | 84 |
## Out of window (dropped, kept as dated background)
- Kiteworks "Blast Radius Problem" — page dated updated 2026-03-25, outside the 30-day window. Its "60% of organizations cannot terminate a misbehaving agent" figure may be cited only as a dated (March 2026) background reference, not an in-window anchor.

## Judge notes
Strongest dialectical pair: S2 ⨂ S1 (S4 support) — C-suite delegates authority (92%) while runtime control is absent (17.5% can stop), and the industry answer is to BUY governance (Workday×C1.ai, ServiceNow) rather than build and test containment. Thesis: governance by acquisition ≠ a tested kill switch.

## Candidate Synthesis Pairs

<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=3 candidates=0 heuristic=- window=2026-11-07..2026-12-07 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->

