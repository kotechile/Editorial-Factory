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
image_alt: "Pick The Agent Topology Before The Token Bill. One dark server rack beside a blazing fan-out of lit rack rows in a data hall, split by a"
synthesis: false
sources:
  - https://www.anthropic.com/engineering/built-multi-agent-research-system
  - https://arxiv.org/html/2503.13657v3
  - https://arxiv.org/abs/2503.13657
  - https://cognition.ai/blog/dont-build-multi-agents
image_path: "context/assets/illustrations/pick-agent-topology-before-the-bill/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_caption: "Pick The Agent Topology Before The Token Bill: A 90.2% win, a 15x token bill, and up to 86.7% failure — the layout, not the model."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
A lead agent with sub-agents beat one strong agent by 90.2% on Anthropic's own research eval — and used about 15 times the tokens of a chat [1]. Two floors below that headline sits the risk: a Berkeley study measured failure rates of 41% to 86.7% across seven open frameworks built the same way [2]. If you are sizing an agent runtime this quarter, the layout is the load-bearing call. Both numbers were measured, not modeled, and they trace back to one call: a fan-out buys parallel context by spending tokens, so the layout — not the model — is what to weigh first when you size the runtime.

<!-- tldr -->
## At a glance
This article gives the architect a rule for choosing agent layouts: when a lead agent should fan out work, when it must stay on one thread, and what the verified fixes are worth when a fan-out starts failing. Every figure carries its source and its as-of date.

<!-- tension -->
## The trade you are making

The two headline numbers come from one mechanism, and the mechanism is the decision. Splitting work across agents gives each worker its own context window, so several lines of thinking run at once. You pay for that parallelism twice: in tokens, and in breakdowns when the workers stop agreeing.

The token side explains the win. On the hard search eval, token use alone explained 80% of the variance in results; tool calls and model choice carried the rest, three factors together reaching 95% [1]. The layout wins because it scales the spend. A single agent already runs at about 4 times the tokens of a chat, and a fan-out runs at about 15 times [1]. At that price the layout only pays where the task is worth it — the firm names the fit as heavy parallel work, data too big for one context window, and many tools [1].

The risk side is measured too. The study tagged more than 1,600 traces across 7 open frameworks [2]. From 150 expert-tagged traces it built a list of 14 failure modes in 3 groups: system design, agents misreading each other, and skipped checks on the result [3]. The same shape that wins 90.2% in one engineered system fails up to 86.7% of the time as shipped in the open ones — the split is honest because the engineered system carries hard effort budgets, a check gate, and a file handoff, and the open ones ship without them. I keep coming back to that gap: the topology is not the variable, the controls around it are.

**By the numbers:**
- **90.2%:** The win for lead-plus-workers over one strong agent on the firm's research eval [1].
- **15x:** The token bill of a fan-out against a chat; a single agent already runs at 4x [1].
- **41% to 86.7%:** The failure band across 7 open frameworks in the study [2].

The failure modes are not exotic. Early agents at Anthropic once spawned 50 sub-agents for one simple query and copied each other's searches [1]. The study's top groups are the same class: vague roles, tasks that drift, workers stepping on each other's choices [2]. Cognition names the mechanism as two rules for builders: share full traces, not just messages, and every action carries a hidden choice — conflicting choices produce bad results [4]. Their joke case is real. One worker builds a Mario background. Another builds a bird that moves nothing like the game. A last agent must merge the mess.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 172" style="background:#0f172a; border-radius:8px; font-family:-apple-system,BlinkMacSystemFont,Segoe UI,Roboto,sans-serif; margin:16px 0; max-width:100%; height:auto;">
  <text x="20" y="36" fill="#f8fafc" font-size="16" font-weight="600">Pick the Agent Topology Before the Token Bill Does</text>
  <text x="20" y="52" fill="#94a3b8" font-size="12">Figures as stated in this article&#x27;s own numbers section (verified figures, %)</text>
  <!-- Row 1 -->
  <text x="20" y="84" fill="#e2e8f0" font-size="13" font-weight="500">The win</text>
  <rect x="240" y="70" width="300" height="18" rx="4" fill="#1e293b"/>
  <rect x="240" y="70" width="270" height="18" rx="4" fill="#818cf8"/>
  <text x="520" y="84" fill="#f1f5f9" font-size="13" font-weight="600">90.2%</text>
  <text x="574" y="84" fill="#64748b" font-size="11">([1])</text>
  <!-- Row 2 -->
  <text x="20" y="132" fill="#e2e8f0" font-size="13" font-weight="500">The failure band across 7</text>
  <rect x="240" y="118" width="300" height="18" rx="4" fill="#1e293b"/>
  <rect x="240" y="118" width="122" height="18" rx="4" fill="#f43f5e"/>
  <text x="372" y="132" fill="#f1f5f9" font-size="13" font-weight="600">41%</text>
  <text x="426" y="132" fill="#64748b" font-size="11">([2])</text>
</svg>

<!-- tactical-insight -->
## What the builders actually did

The people closest to these systems converged on two tests, applied in order. Both come from the measured record, not from a vendor slide.

**Test 1 — can the work be split?** Research, wide scans, and multi-entity lookups decompose into parts that do not depend on each other. Each worker digs in its own context and returns a short result [1]. Most coding and most transactional work do not split, because the workers' hidden choices conflict. There the default stands: one linear agent, with a summary step to compress long histories if the context fills [4]. Anthropic's own coding agent shows the same restraint — its sub-agents answer questions and never write code in parallel, because a worker without the main thread's context cannot make safe calls [4].

**Test 2 — can you check the result before it acts?** If a fan-out's output reaches the world with no check on it, you have shipped the failure group the study's interventions priced. Adding a task-level check to one open framework lifted task success by +15.6% on the coding benchmark, same prompt, same model [2]. Fixing the role text alone — how the lead describes each task — added +9.4% with the same model [2]. My reading of those two numbers: the second is the cheapest win in the whole record, and most teams skip it.

The budgets that stop the 50-worker failure at the source come from the same engineering post [1]. Vague delegation like "research the chip shortage" led workers to duplicate effort, so the team wrote effort rules into the lead's prompt: a simple lookup gets 1 agent and 3–10 tool calls, a comparison gets 2–4 sub-agents with 10–15 calls each, deep work gets more than 10 sub-agents with divided scope [1].

Two structural choices carry the rest. First, route worker output around the coordinator: the firm writes sub-agent work to a file store and passes back references, so big outputs stay out of the chat history and nothing gets garbled on the relay [1]. Treat that as your interface boundary — the lead trades pointers, not payloads. Second, budget the fan-out like any capacity buy. At 15 times the tokens of a chat [1], the fan-out tier is a purchase, not a default, and you size it against task value.

<!-- nuanced-takeaway -->
## The catch

The 90.2% was earned by the budgets, the check gate, and the file handoff — not by the fan-out itself, and that is the whole lesson. Copy the three cheap controls before you copy the topology. The check gate bought +15.6% and the role text bought +9.4% [2], and both cost less than any model swap. The 41–86.7% band [2] is the price of the same layout shipped without them.

What I am watching is the one number that settles the trade on a real stack: tokens per completed task, tracked against the failure rate of the run, per workload. Where that ratio stays flat as you add workers, the layout is paying. Where it climbs, you bought parallelism and got duplicates — and the fix list is the same three controls, in the same order, every time. The wider cost picture for this stack sits in the [Autonomous & Agentic Workflows hub](/category/autonomous-agentic-workflows/).

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your Multi-Agent Failure Has a Shape" -> /agent-failure-topology-not-model/ [same site (aichieve.net); same category; topical overlap: agent, multi-agent, topology] Link "Your Multi-Agent Failure Has a Shape" in the section where the article touches agent, multi-agent, topology. -->
<!-- internal-link hint: "Agent Memory Management" -> /your-memory-tier-is-solved-29-of-199/ [same site (aichieve.net); same category; topical overlap: agent, beat] Link "Agent Memory Management" in the section where the article touches agent, beat. -->
<!-- internal-link hint: "Agent Timeouts: Pick 0.1%, Not a Round Number" -> /agent-timeout-false-alarm-budget/ [same site (aichieve.net); same category; topical overlap: agent, pick] Link "Agent Timeouts: Pick 0.1%, Not a Round Number" in the section where the article touches agent, pick. -->
## Related reading

- [Your Multi-Agent Failure Has a Shape](/agent-failure-topology-not-model/) — more on Autonomous & Agentic Workflows
- [Agent Memory Management](/your-memory-tier-is-solved-29-of-199/) — more on Autonomous & Agentic Workflows
- [Agent Timeouts: Pick 0.1%, Not a Round Number](/agent-timeout-false-alarm-budget/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources

1. Anthropic Engineering — [How we built our multi-agent research system](https://www.anthropic.com/engineering/built-multi-agent-research-system) (figures as of 2026-12-07 retrieval; measured on Anthropic's internal research eval and the BrowseComp benchmark).
2. Cemri et al. — [Why Do Multi-Agent LLM Systems Fail? (the failure taxonomy study), v3 revised 2025-10-26](https://arxiv.org/html/2503.13657v3) (failure rates and intervention gains as of that revision).
3. Study abstract — [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) (taxonomy provenance: 150 annotated traces, agreement score 0.88, 14 modes, 3 groups, 1,600+ traces across 7 frameworks).
4. Walden Yan (Cognition) — [Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) (context rules for agent builders, June 2025).
