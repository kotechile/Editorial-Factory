---
title: "Agent Chain Concurrency: The Knee Does Not Care That It Is an Agent"
vertical: multi_agent_enterprise_fabric
meta_title: Why Your Agent Chain Needs Admission Control
meta_description: The same 10,000-transaction knee that governs database concurrency governs agent chains — unbounded fan-out buys less throughput, and the fix is deadlines, a bounded pool and a queue, not a better model.
primary_keyword: agent chain concurrency
secondary_keywords: [admission control, per-hop deadlines, agent orchestration, backpressure, event bus]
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
image_path: "context/assets/illustrations/your-agent-chain-has-no-bouncer/featured.jpg"
image_style: "cinematic_still"
image_model: "flux"
image_alt: "Agent Chains Need Admission Control. Database server shown twice: connection slots jammed and amber on the left, a few green-lit slots with"
image_caption: "Agent Chains Need Admission Control: Past the concurrency knee, more in-flight calls mean less throughput — the fix."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
Say the coordinator out loud and it sounds absurd: a database server will finish the same 10,000 transactions sooner by running 5, 10 or 20 at a time than by running 500 at a time [1]. Every services team knows this. Then the same team wires up an agent chain — planner calls researcher, researcher calls writer, writer calls the connector that commits to the order system — and gives it no admission control at all. Every agent that wakes up opens a session, holds it through model turns that take seconds each, and calls the next hop while it waits. The queue is whatever the framework defaults to, which is to say: there is no queue. A chain is a synchronous call graph wearing a model, and it fails the way such graphs have failed since before anyone said "prompt."

<!-- tldr -->
Agent chains that fan out without limits hit the same concurrency wall as any database server, only faster, because each agent holds its slot through long model turns. The fix is the old contract: a deadline per hop, a small bounded pool, and a queue that absorbs the burst.

<!-- tension -->

## The big picture:

The timeline here is long, and worth stating once. The PostgreSQL wiki published its knee finding in 2015, and the page's current revision still carries it. The default connection cap it sits against — 100 — is what the current PostgreSQL documentation ships, checked against the December 2026 docs. The cloud quotas at the end of this piece come from Amazon's December 2026 limits pages. None of these numbers has moved in years, and none moves with a model release.

The mechanism is not a database opinion; it is arithmetic. Work gets done faster while the machine has spare capacity. Once every resource is busy, a new caller does not add work — it adds a contestant, and the contestants fight over what is left. That turning point is the knee, and PostgreSQL ships no built-in pool or gate on purpose [1]. The usual default is 100 connections, and every slot costs memory whether or not it carries work [2].

Now put an agent in front of that server. An application takes a slot, runs a statement in a millisecond, and lets go. An agent takes a slot and holds it while it thinks: a model turn here, a tool call there, a retry in between. One agent job behaves like a set of long-running calls that refuse to end. Fan enough jobs out and they multiply into open sessions nobody configured, and the 100-slot default [2] is not a queue — it is a wall the jobs bounce off with a too-many-connections error. I read the wiki page twice before accepting the punchline, because it inverts the intuition: the request that waits its turn often finishes sooner than the one that starts immediately into a busy server [1].

## By the numbers

- 10,000 transactions finish faster at 5–20 in flight than at 500, per the PostgreSQL wiki's knee finding [1].
- 100 connections is the typical default cap per server, and each slot costs shared memory [2].
- 500,000 events per second is the fixed ingestion quota on a single Amazon event bus [3].

<!-- tactical-insight -->

## The call

Here is the decision this piece exists to settle: when the coordinator gets a request, does every job launch at once, or does it wait for a slot? I have made this call on my own pipelines, and I land on the same side every time — cap it, and let the queue do the worrying. Three controls, all old, all boring.

**Per-hop deadlines.** In a hand-built call graph, every client says how long it will wait, and a parent whose time is up stops paying for the children. In agent chains the timeout usually sits only at the top — run the whole workflow for N minutes — so a wedged middle hop keeps burning tokens and holding slots until the whole budget dies. A deadline on each hop, passed down from the parent, means the run costs what the slowest useful path costs. If you also want the run to survive a mid-flight crash rather than merely stop paying for it, that is a different contract — [snapshot recovery covers that other half](/agent-crash-snapshot-recovery-cost/).

**A bounded pool with a queue.** The wiki's counterintuitive finding cuts in the orchestrator's favor: a request that waits its turn often finishes sooner than one that starts right away into a busy server [1]. So run a fixed small number of agent jobs per dependency. Not because parallelism is scary — because past the knee it buys waiting time and loses work done.

**A bus that absorbs the burst.** The provider-side evidence is written into every managed queue quota. Amazon EventBridge — the managed event-routing service — takes 500,000 events per second per bus and does not let you raise that quota [3]. Its API gateway, which fronts HTTP endpoints, throttles at 10,000 calls per second per account per Region, with a small bucket of burst capacity on top [4]. The intent shows in the shape: the platform takes a spike into a durable buffer and drains it at the rate the target can sustain. An agent writing to the order system through a queue gets exactly that — a five-minute outage costs queue depth instead of a pile-up of crashed runs.

<!-- nuanced-takeaway -->

## The catch

The fix is dull, and my bet is most stacks still skip it, because "limit how many run at once" reads like a shame number next to a budget built on parallelism. It is the opposite. The queue is what lets the fleet stay big without every job touching the target in the same second.

So run the Monday-morning audit: one chain, three questions. How many jobs may be in flight at once? What deadline does the hop that touches the system of record carry? What happens to a job that arrives while the pool is full? If the answers are "however many," "the whole-run timeout," and "it runs anyway," nothing stands between the chain and the knee.

The correction is not exotic, and I would take it over a bigger model every time. Cap in-flight jobs per dependency at a number the target can sustain — for a database behind the chain, single digits to low tens, per the knee data [1]. Give each hop its own deadline and pass the parent's budget down. Put the burst behind a queue whose drain rate is documented. Amazon's bus publishes a 500,000-per-second quota [3]. Its gateway publishes a 10,000-per-second one [4]. Nothing here is specific to models; that is the point. The knee has been there since before the first agent shipped, and it will not move because the workload now reasons.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "91% Precision, 66 Days Late" -> /agent-detector-precision-66-days/ [same site (aichieve.net); same category; topical overlap: agent, chain] Link "91% Precision, 66 Days Late" in the section where the article touches agent, chain. -->
<!-- internal-link hint: "Multi-agent Topology" -> /pick-agent-topology-before-the-bill/ [same site (aichieve.net); same category; topical overlap: agent, time] Link "Multi-agent Topology" in the section where the article touches agent, time. -->
<!-- internal-link hint: "Stripe Accounting Software" -> /stripe-accounting-software-solving-the-payout-black-box-with/ [same site (aichieve.net); same category; topical overlap: agent, transactions] Link "Stripe Accounting Software" in the section where the article touches agent, transactions. -->
## Related reading

- [91% Precision, 66 Days Late](/agent-detector-precision-66-days/) — more on Autonomous & Agentic Workflows
- [Multi-agent Topology](/pick-agent-topology-before-the-bill/) — more on Autonomous & Agentic Workflows
- [Stripe Accounting Software](/stripe-accounting-software-solving-the-payout-black-box-with/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources

- [1] PostgreSQL wiki, "Number Of Database Connections" — https://wiki.postgresql.org/wiki/Number_Of_Database_Connections
- [2] PostgreSQL Documentation, "Connections and Authentication" — https://www.postgresql.org/docs/current/runtime-config-connection.html
- [3] Amazon EventBridge quotas — https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-quota.html
- [4] Amazon API Gateway limits — https://docs.aws.amazon.com/apigateway/latest/developerguide/limits.html
