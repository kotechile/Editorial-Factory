---
title: "Multi-agent Topology: Pick the Agent Topology Before the Token Bill Does"
vertical: agentic_ai
meta_title: "Pick the Agent Topology Before the Token Bill Does"
meta_description: "A lead-plus-workers setup beat one agent by 90.2% on research work but burned 15x the tokens, and open frameworks failed up to 86.7% of the time. How to choose the layout for your agent system."
primary_keyword: multi-agent topology
secondary_keywords: [orchestrator worker pattern, agent context engineering, single-threaded agent, agent failure taxonomy]
kind: evergreen
archetype: evergreen
evergreen: true
persona: ai_architect
one_big_thing: "Anthropic measured a 90.2% win for a lead-agent-plus-workers setup on research work — and a 15x token bill. A Berkeley study measured failure rates of 41% to 86.7% across open agent frameworks. Two tests pick the right layout per workload: can the work be split, and can you check the result before it acts."
date: 2026-12-07
slug: pick-agent-topology-before-the-bill
image_featured: ""
image_alt: ""
synthesis: false
sources:
  - https://www.anthropic.com/engineering/built-multi-agent-research-system
  - https://arxiv.org/html/2503.13657v3
  - https://arxiv.org/abs/2503.13657
  - https://cognition.ai/blog/dont-build-multi-agents
---

<!-- lead -->
A lead agent with sub-agents beat one strong agent by 90.2% on Anthropic's own research eval — and used about 15 times the tokens of a chat [1]. Two floors below that headline sits the risk: a Berkeley study measured failure rates of 41% to 86.7% across seven open frameworks built the same way [2]. If you are sizing an agent runtime this quarter, the layout is the load-bearing call. Both numbers were measured, not modeled.

<!-- tldr -->
## At a glance
This piece gives the architect a decision rule for agent layouts: when a lead agent should fan out work, when it must stay on one thread, and what the verified fixes are worth when a fan-out starts failing. Each figure carries its source and its as-of date.

<!-- tension -->
## The trade you are making

Every figure here comes from two dated sources: Anthropic's engineering post on its multi-agent research system, and a Berkeley failure-taxonomy study last revised 2025-10-26 [1][2]. Cognition's context rules, from June 2025, supply the mechanism [4]. Nothing here is a vendor's promise.

The numbers converge on one mechanism. A fan-out splits context, and split context buys parallel thinking. You pay for it twice: in tokens, and in breakdowns.

Token spend drives the gains. On the hard search eval, token use alone explained 80% of the variance in results; tool calls and model choice carried the rest, three factors together reaching 95% [1]. Splitting work across agents, each with its own context window — the working memory an agent reads and writes as it runs — is how that spend gets bought. The layout wins because it scales tokens, and the 80% figure is the proof in the same breath.

A single agent is already pricey. It uses about 4 times the tokens of a chat. A fan-out uses about 15 times more [1]. At that rate the layout only pays where the task is worth it. Anthropic names the fit: heavy parallel work, data too big for one context window, and many tools.

The risk is measured too. The study tagged more than 1,600 traces across 7 open frameworks. From 150 expert-tagged traces it built a list of 14 failure modes in 3 groups: system design, agents misreading each other, and skipped checks on the result [2][3]. The same layout that wins 90.2% in one engineered system fails up to 86.7% of the time as shipped in the open ones. Engineered versus shipped is the honest split.

The failure modes are not exotic. Early agents at Anthropic once spawned 50 sub-agents for one simple query and copied each other's searches [1]. The top groups in the study are the same class: vague roles, tasks that drift, workers stepping on each other's choices [2]. Cognition states the mechanism as two rules: share full traces, not just messages, and every action carries a hidden choice — conflicting choices produce bad results [4]. Their joke case is real. One worker builds a Mario background. Another builds a bird that moves nothing like the game. A last agent must merge the mess. I read the taxonomy twice before accepting how ordinary the failures are — none of the 14 modes requires anything to break.

## By the numbers

- Token use alone explained 80% of result variance on the hard search eval; three factors together reached 95% [1].
- Failure rates ran 41% to 86.7% across seven open multi-agent frameworks [2].
- A task-level check added +15.6% task success; better role text alone added +9.4% [2].

<!-- tactical-insight -->
## What the builders did

Two tests pick the layout, in order.

**Test 1 — can the work be split?** Research, wide scans, and multi-entity lookups decompose into parts that do not depend on each other. Each worker digs in its own context and returns a short result [1]. Most coding and most transactional work do not split: the choices conflict. So the default stands — one linear agent, with a summary step to compress long histories if the context fills [4]. Anthropic's own coding agent shows the same restraint: its sub-agents answer questions and never write code in parallel, because a worker without the main thread's context cannot make safe calls [4].

**Test 2 — can you check the result before it acts?** If the fan-out's output reaches the world with no check on it, you have shipped the failure group the interventions priced. The measured returns are on the numbers block above: +15.6% for a task-level check, +9.4% for role text alone, same prompt, same model in both cases [2].

The second gain is the cheap one. Anthropic found that vague delegation — "research the chip shortage" — led workers to duplicate effort, so the team wrote budgets into the lead's prompt: a simple lookup gets 1 agent and 3–10 tool calls, a comparison gets 2–4 sub-agents with 10–15 calls each, deep work gets more than 10 sub-agents with divided scope [1]. Hard budgets stop the 50-worker failure at the source.

Two structural choices carry the rest. First, route worker output around the coordinator: the firm writes sub-agent work to a file store and passes back references, so big outputs stay out of the chat history and nothing gets garbled on the relay [1]. Treat that as your interface boundary — the lead trades pointers, not payloads. Second, budget the fan-out like any capacity buy. At 15 times the tokens of a chat [1], the fan-out tier is a purchase, not a default. What I am watching next is whether the open frameworks absorb these two controls, because that would close the 41–86.7% gap without anyone changing models.

<!-- nuanced-takeaway -->
## My read on the split

The 90.2% was earned by the budgets, the check gate, and the file handoff — not by the fan-out itself. Strip those three controls and you do not have a weaker version of the winning system; you have the shipped frameworks, failing 41% to 86.7% of the time [2]. That is the whole lesson in my view: copy the three cheap controls first. A task-level check and a rewritten role description bought +15.6% and +9.4% respectively [2], which costs less than any model swap. The topology is the visible decision, but the controls are the ones that carry it.

<!-- internal-links -->

## Sources

1. Anthropic Engineering — [How we built our multi-agent research system](https://www.anthropic.com/engineering/built-multi-agent-research-system) (figures as of 2026-12-07 retrieval; measured on Anthropic's internal research eval and the BrowseComp benchmark).
2. Cemri et al. — [Why Do Multi-Agent LLM Systems Fail? (the failure taxonomy study), v3 revised 2025-10-26](https://arxiv.org/html/2503.13657v3) (failure rates and intervention gains as of that revision).
3. Study abstract — [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) (taxonomy provenance: 150 annotated traces, agreement score 0.88, 14 modes, 3 groups, 1,600+ traces across 7 frameworks).
4. Walden Yan (Cognition) — [Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) (context rules for agent builders, June 2025).
