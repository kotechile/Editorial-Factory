---
title: Agent Rollback Is Shipping. The Judgment Isn't.
vertical: agentic_resilience_failure
kind: news
persona: infra_engineer
one_big_thing: "AWS and Basis shipped a formally verified undo button for agent S3 calls this month and Rollikey turned the same pattern into a 60-second airlock — but the same window's session data shows 91.5% of resolved agent failures still needed a human correction, so rollback buys back the attempt while the judgment stays with you."
date: 2026-12-02
slug: agent-rollback-shipping-judgment-isnt
synthesis: true
sources:
  - https://www.basis.ai/blog/undo-for-agents/
  - https://dorcohen.dev/posts/no-free-lunch-no-free-rollback/
---

<!-- lead -->

On November 17, Basis and Amazon Web Services (AWS)'s Automated Reasoning Group published a verified undo button for Amazon S3 [1]. A "compensator" sits between a coding agent and the application programming interface (API). It records how to undo every state-changing call. It refuses any call it cannot undo [1]. Nine days later, Rollikey shipped the same pattern as a public repo [4]. It adds exact rollback and a 60-second blast-radius airlock for the Model Context Protocol (MCP), PostgreSQL, Stripe, S3, GitHub and Slack. Agent rollback is no longer a proposal, and it is infrastructure you can deploy.

<!-- tldr -->

## At a glance

Agent rollback is real shipping code now. Basis's verified compensator restored 13 of 31 agent tasks with zero observed errors across 1,860 evaluations [1]. But undo only makes the attempt cheap. In 20,574 real sessions, 91.5% of resolved agent failures still needed a human correction [2].

<!-- tension -->

## The big picture:

I read the Basis numbers twice before the lift looked real. The verified build completed and restored 13 of 31 tasks, up from 1 [1]. Across 60 checkpoints it showed no observed errors or state mismatches in 1,860 evaluations [1]. The unverified build ran the same runs and piled up 43 errors and one mismatch [1]. That is the gap between an undo button that works and one that corrupts state while pretending to fix it.

The other half comes from an undo thesis built on session data. A study of 20,574 real coding-agent sessions reports that 90.5% of the problems developers pushed back on cost effort and trust, not irreversible damage [2]. The same study says 91.5% of resolved failures still ended with the developer fixing the agent [2]. Neither source states what the pair forces. My take, held loosely: undo changes the price of trying, and it does not change the price of judging. The attempt is now free to make and free to reverse. Yet someone still has to say which attempt was right.

The blind-spot side agrees. Suncly's MCP Reliability Index audited 432 company MCP servers in the official list [3]. It found 74% would not answer "what can an agent do?" without a login. And among the 25 best-known responders, 18 leave at least one input undescribed. Cloudflare tops the list at a 100% missing-description rate across 407 context tokens [3]. An agent that cannot know what a tool does cannot know what it is about to undo.

The human check is also skimmed. Claude Code users accept 93% of the permission prompts shown to them [2], so rollback leaves standing a control we rush through every time. The direction of the window is clear, because the industry spent it buying back attempt capacity. The compensator's guarantee is bounded: it proves the rollback touches only what the forward actions touched [1]. It does not prove the state is restored to the correct values, and the runs assume no concurrent writers [1]. In my reading, that makes judgment scarcer, not less needed. Cheaper attempts mean more attempts, and every one lands on a person deciding: is this the right one?

## By the numbers

- **13 tasks restored** by the verified build, out of 31 attempted [1].
- **1,860** runs across 60 checkpoints with zero observed errors for that build [1].
- **91.5%** of resolved agent failures still needed the human to correct the agent, in a study of 20,574 sessions [2].
- **74%** of 432 registry MCP servers stay silent when asked pre-login what an agent can do [3].

<!-- tactical-insight -->

## What I'd watch:

The pattern is commoditizing fast. What I watch for is who staffs the attempt-judging loop, because that is where the undo economics pay off or wash out.

1. **Compensator coverage beyond S3.** Basis names the roadmap [1]. Extend to the rest of AWS, then to every API where a compensator helps. The moment one ships for your agents' real target, hand-rolled rollback code becomes dead weight.

2. **The 60-second airlock as a default control.** Rollikey prices human attention at sixty seconds per dangerous call [4]. That is the same never-zero budget the reversibility thesis describes [2].

3. **Pre-login tool descriptions.** Suncly plans a December 17 release that moves from static descriptions to actually calling tools [3]. If 74% of MCP servers stay unanswerable pre-login, an agent cannot tell whether an action is reversible before taking it. Check your own registry entries.

<!-- nuanced-takeaway -->

## The catch

The two legs of the November window answer different halves of one question. My read, held loosely: the rollback layer removes the fear of the mistake, and it does nothing about the judgment of the attempt. The 91.5% figure from the session study still holds [2]. And the verification itself is scoped: zero observed failures on a benchmark is not a promise of correct behavior [1]. Undo makes the attempt cheap and quietly makes human attention the scarce thing again: which attempt was the right one? That question stays with the engineer. The infra decision is not whether to deploy the compensator. Every serious team should ship it, because the freed hours have to land somewhere. The same study says steering early wins: settle the design, name the constraints, review the plan before the code [2]. An agent with unlimited reversible attempts still cannot do that part alone. That is where [undo is already 14.6x cheaper](/your-undo-is-14-6x-cheaper/), and the judgment budget is what the rollback wave leaves behind.

<!-- internal-links -->

## Sources

- [1] Basis (Feser, Pimpalkhare, Tavares), "Synthesizing Rollback Systems for Safer Agents," November 17, 2026 — https://www.basis.ai/blog/undo-for-agents/
- [2] Dor Cohen, "No Free Lunch, No Free Rollback: Where Agents Need Engineers," November 15, 2026 — https://dorcohen.dev/posts/no-free-lunch-no-free-rollback/
- [3] Fomo.Observer, "Suncly launches AI agent reliability index with Cloudflare topping blind-spot list," November 26, 2026 — https://fomo.observer/suncly-launches-ai-agent-reliability-index-with-cloudflare-topping-blind-spot-list/
- [4] Rollikey repository, "Deterministic rollback & 60-second blast-radius airlock for AI agents," November 30, 2026 — https://github.com/rollikey/rollikey
