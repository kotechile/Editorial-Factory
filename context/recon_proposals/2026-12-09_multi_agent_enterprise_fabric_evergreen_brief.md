# Evergreen Brief: multi_agent_enterprise_fabric — 2026-12-09

**Archetype:** evergreen
**Vertical:** multi_agent_enterprise_fabric
**Persona:** ai_architect
**Decision the reader is facing:** When an agent chain hands work to the next agent — or lands on the system of record — how many calls may be in flight at once: unbounded fan-out on hope, or a bounded pool with per-hop deadlines and a queue that absorbs the burst?
**Durability:** The concurrency knee is a property of servers, not model versions. PostgreSQL's max_connections default is typically 100 as of the current docs (checked 2026-12-09), the PostgreSQL wiki's "10,000 transactions faster at 5–20 at a time than 500" finding has stood since 2015 as of that page's current revision, API Gateway's 10,000 requests-per-second default throttle is per account per Region as of the December 2026 limits page, and EventBridge's 500,000 events-per-second bus quota is No-adjustable as of that same December 2026 quota page. None of these figures moves with the next model release.
**De-dup:** `2026-12-02_agents-write-path-17-9-safe` is this vertical's nearest prior artifact within 180 days and it argues the write-path *safety* gate — that a probabilistic agent must not be the process committing to a system of record (17.9% vs 93.4%). This piece argues the *concurrency* contract in front of the chain — admission control, per-hop deadlines and queueing between agents — which the write-path piece does not raise. Also checked cross-vertical: `2026-11-03_your-pool-becomes-2000-connections` (connection-pool exhaustion, infra beat) — mechanism differs: a static pool multiplied by pods versus an agent chain's dynamic fan-out; and `2026-10-14_one-approval-two-payments` (checkpoint/resume), a different failure class.
**Thesis:** An agent chain is a synchronous RPC chain wearing a model, so it fails like one: past the concurrency knee, more in-flight calls mean less throughput and a crashed dependency means a pile-up — the production fix is the classic RPC contract, per-hop deadlines, bounded concurrency with queueing, and a burst-absorbing bus in front of anything stateful, not a better model.
**Lead:** The vertical's own primary_angles ("durable execution state persistence", "ERP/SAP/Workday event-driven integration bus") plus the persona's `wants` ("state recovery patterns, microservice RPC boundaries") in `context/personas.json`; the mechanism text is `context/growth_os/founder-voice.md` §3 (saga chains, event-bus gateways) and the field friction is `context/growth_os/customer-truth.md` Anecdote 1 (a chain that fanned out with no coordinator). No published artifact in this vertical carries the RPC/admission-control angle — verified against 516 rows of the published log.

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | PostgreSQL wiki — Number Of Database Connections | https://wiki.postgresql.org/wiki/Number_Of_Database_Connections | 2026-12-09 | 10,000 transactions complete faster at 5, 10 or 20 at a time than at 500 at a time — throughput falls past the concurrency "knee" once resources saturate | measured |
| 2 | PostgreSQL docs — Connections and Authentication | https://www.postgresql.org/docs/current/runtime-config-connection.html | 2026-12-09 | 100 connections is the typical default for max_connections, and each slot costs shared memory | measured |
| 3 | AWS EventBridge quotas | https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-quota.html | 2026-12-09 | 500,000 events per second per bus is the Custom Event Bus ingestion quota, and it is not adjustable | vendor claim |
| 4 | Amazon API Gateway limits | https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html | 2026-12-09 | 10,000 requests per second per account per Region is the default throttle, with token-bucket burst capacity | vendor claim |

## Candidate topics considered
| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Agent chains need admission control: per-hop deadlines, bounded in-flight calls and a burst-absorbing bus | 9 | 9 | 8 | 8 | 8.6 | **winner** |
| Event-bus contract for the ERP write path (schema-validated events as the agent→SAP interface) | 8 | 8 | 6 | 7 | 7.5 | dropped — nearest prior `2026-12-02_agents-write-path-17-9-safe` already owns the write-path gate thesis |
| MCP gateway isolation of the legacy core (re-argued from the 45,000-query anecdote) | 7 | 7 | 5 | 6 | 6.5 | dropped — re-argues `2026-12-02_agents-write-path-17-9-safe`; the anecdote itself is that article's evidence |

## Gate result
<!-- written by scripts/evergreen_gate.py — do not hand-edit; re-run the gate if you edit a row -->

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=4 fetched=4 sources=4 hosts=3 decision="sha1:60cec476b6" dedup="matched a prior artifact: 2026-12-02_agents-write-path-17-9-" window_days=180 checked_at=2026-12-09T18:03:02+00:00 -->
<!-- evergreen-gate:end -->
