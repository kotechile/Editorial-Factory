---
title: "Agent Chain Concurrency: The Knee Doesn"
vertical: multi_agent_enterprise_fabric
meta_title: Why Your Agent Chain Needs Admission Control
meta_description: The same 10,000-transaction knee that governs database concurrency governs agent chains — unbounded fan-out buys less throughput, and the fix is deadlines, a bounded pool and a queue, not a better model.
primary_keyword: agent chain concurrency
secondary_keywords: [admission control, per-hop deadlines, agent orchestration, backpressure, event bus]
kind: evergreen
archetype: evergreen
primary_keyword: agent chain concurrency
kind: evergreen
archetype: evergreen
evergreen: true
persona: ai_architect
one_big_thing: "A database server completes 10,000 transactions faster at 5–20 in flight than at 500, and a chain of agents calling the next agent is a synchronous call chain wearing a model — past the concurrency knee, more in-flight calls mean less throughput, so the fix is per-hop deadlines, a bounded pool and a burst-absorbing queue, not a better model."
date: 2026-12-09
slug: your-agent-chain-has-no-bouncer
sources:
  - https://wiki.postgresql.org/wiki/Number_Of_Database_Connections
  - https://www.postgresql.org/docs/current/runtime-config-connection.html
  - https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-quota.html
  - https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html
---

<!-- lead -->

Say the coordinator out loud and it sounds absurd: a database server will finish the same 10,000 transactions sooner by running 5, 10 or 20 at a time than by running 500 at a time [1]. Every services team has internalized this about databases. Then the same team wires up an agent chain — planner calls researcher, researcher calls writer, writer calls the connector that commits to the order system — and gives it no admission control at all. Every agent that wakes up opens a session, holds it through model turns that take seconds each, and calls the next hop while it waits. The queue is whatever the framework defaults to, which is to say: there is no queue. A chain is a synchronous remote procedure call (RPC) chain — one program calling another and blocking until the answer comes back — wearing a model, and it fails the way such chains have failed since before anyone said "prompt."

<!-- tldr -->

## At a glance

This article is for architects wiring agent chains that call each other and land on systems of record. Its finding: the chain hits the same concurrency wall any server does, faster, because each agent holds its slot through long model turns — and the fix is deadlines, a small pool and a queue.

<!-- tension -->

## The knee is not a database opinion

The PostgreSQL wiki page on this states the mechanism plainly, and the finding has stood on that page since 2015 — the current revision, checked 2026-12-09, still carries it [1]. Work gets done faster while the machine has spare capacity. Once the machine is busy, more callers make everything slower, because they now fight over what is left. That turning point — the knee — is intrinsic to any server with finite room, and PostgreSQL ships no built-in pool or gate on purpose [1]. The usual default is 100 connections, and every slot costs memory whether or not it carries work [2].

Now put an agent in front of that server, and the cause-and-effect chain is what matters. An app takes a slot, runs a statement in a millisecond, and lets go. An agent takes a slot and holds it while it thinks: a model turn here, a tool call there, a retry in between. One agent job therefore behaves like a dozen long-running calls, each one parked on the server for seconds instead of milliseconds. Twenty agent jobs fan out into a few hundred open sessions without anyone configuring anything, and the 100-slot default is not a queue — it is a wall the jobs bounce off with a too-many-connections error. I read the wiki's numbers three times before I accepted the direction of them: fewer in flight, done sooner. The knee does not care what the workload is.

## By the numbers

- 500,000 — events per second a single event bus may ingest, a fixed quota [3]
- 10,000 — calls per second an account may push through the gateway per Region, burst aside [4]

<!-- tactical-insight -->

## The call

Here is the decision this article exists to settle: when the coordinator gets a request, does every job launch at once, or does it wait for a slot? I have made this call on my own pipelines, and I land on the same side every time — cap it, and let the queue do the worrying. Three controls, all old, all boring.

**Per-hop deadlines.** In a hand-built call graph, every client says how long it will wait, and a parent whose time is up stops paying for the children. In agent chains the timeout usually sits only at the top — run the whole workflow for N minutes — so a wedged middle hop keeps burning tokens and holding slots until the whole budget dies. A deadline on each hop, passed down from the parent, means the run costs what the slowest useful path costs.

**A bounded pool with a queue.** A bounded pool is a bouncer at the door: everyone still gets in, just not all at the same second. The wiki's finding cuts in the orchestrator's favor here — a request that waits its turn often finishes sooner than one that starts right away into a busy server [1]. So run a fixed small number of agent jobs per dependency. Not because parallelism is scary — because past the knee it buys waiting time and loses work done.

**A bus that absorbs the burst.** The provider-side evidence is written into every managed quota. Amazon EventBridge (a managed event bus — a durable buffer that receives events and delivers them to targets) takes 500,000 events per second per bus and does not let you raise it [3]. Amazon's API Gateway (the managed front door for HTTP services) throttles at 10,000 calls per second per account per Region, with a small burst buffer on top [4]. The intent shows in the shape: the platform takes a spike into a durable buffer and drains it at the rate the target can take. An agent writing to the order system through a queue gets exactly that — a five-minute outage costs queue depth instead of a pile-up of crashed runs.

<!-- nuanced-takeaway -->

## The catch

The fix is dull, and my bet is most stacks still skip it, because "limit how many run at once" reads like a shame number next to a budget built on parallelism. It is the opposite. The queue is what lets the fleet stay big without everyone touching the target at the same second. Monday-morning audit, one chain, three questions: how many jobs may be in flight at once, what deadline the hop that touches the system of record carries, and what happens to a job that arrives while the pool is full. If the answers are "however many," "the whole-run timeout," and "it runs anyway," nothing stands between the chain and the knee.

The correction is not exotic, and I would take it over a bigger model every time. Cap in-flight jobs per dependency at a number the target can sustain — for a database behind the chain, single digits to low tens, per the knee data [1]. Give each hop its own deadline and pass the parent's budget down. Put the burst behind a queue whose drain rate is documented, the way Amazon's bus and gateway publish theirs [3]. Nothing here is specific to models; that is the point. The knee was there before the first agent shipped, and it will not move because the workload now reasons.

## Sources

- [1] PostgreSQL wiki, "Number Of Database Connections" — https://wiki.postgresql.org/wiki/Number_Of_Database_Connections
- [2] PostgreSQL Documentation, "Connections and Authentication" — https://www.postgresql.org/docs/current/runtime-config-connection.html
- [3] Amazon EventBridge quotas — https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-quota.html
- [4] Amazon API Gateway limits — https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html
