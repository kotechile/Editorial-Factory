---
title: "Your Agent Pays Twice: The Fleet-Scale Trap"
vertical: multi_agent_enterprise_fabric
kind: news
persona: ai_architect
one_big_thing: "Six agent tools' own crash-recovery re-ran an approved payment in all 140 measured crashes, the same week a practitioner essay put 2–100+ agents in one devbox. The once-only guarantee has to live in your fabric, not in any tool's checkpoint."
date: 2026-12-09
slug: agent-pays-twice-crash-resume
synthesis: true
sources:
  - https://salahmakboul.github.io/call4agents/leaderboard/
  - https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/
image_path: "context/assets/illustrations/agent-pays-twice-crash-resume/featured.jpg"
image_style: "cinematic_still"
image_model: "flux"
image_alt: "Agent Crash Recovery Pays Twice. Payment terminal printing a second identical receipt beside the first, fault lamp lit, dark control room"
image_caption: "Agent Crash Recovery Pays Twice: One lost checkpoint is one duplicate charge — a hundred-agent fleet multiplies."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
meta_title: "Your Agent Pays Twice: The Fleet-Scale Trap"
meta_title_source: "derived_from_title"
meta_description: "An approved payment ran twice in every counted crash across six agent toolkits, because none of them guards the payment outside the chat."
meta_description_source: "derived_from_lead"
---

<!-- lead -->
An approved payment ran twice in every counted crash across six agent toolkits, because none of them guards the payment outside the chat. The same month, the loudest practitioner essay of the month puts "2–100+ Claudes in a devbox," all talking to each other. The fleet is scaling into a durability hole its own resume paths hold open. The fix is an old pattern most agent teams have not imported yet.

<!-- tldr -->
## At a glance
A crash-test leaderboard killed an agent job right after a human approved one payment, then resumed it the way each toolkit documents. Every crash run paid twice. That result collides with the fleet thesis: many agents, many approvals, one promise still missing.

<!-- tension -->
## The fleet arrives before exactly-once does

I'll start with the test, because it is small and its setup is easy to hold in your head. A person approves one payment. The tool pays. The process dies before the framework saves its progress, and a new process picks up the way the framework's own documentation says to resume — the documented path, not a sabotage setup. The test ran on November 30 and again on December 1. It publishes its evidence: 545 run files, counted on one machine [1]. Every crash run paid twice, and every control run that never crashed paid once. That is 140 crash runs and 140 control runs, with the same answer in each column [1]. The test calls each framework what it is: a saver of conversations, not a guard on the outside world.

The same week, Patrick McKenzie called multiagent coding "as much of a paradigm shift as LLMs coding." He described Grimm, a hedge fund's internal orchestrator: "2–100+ Claudes in a devbox. They can talk to each other." The labs, he notes, have not shipped good tools for this yet, so the early adopters wire it themselves [2].

I read those two facts as one fact. One agent, one approval, a broken resume: one duplicate charge. A fleet of a hundred agents holds hundreds of approvals — invoices, provisioned servers, sent notices — and the same lost state is no longer an edge case. It scales with the fleet. A Michigan audit with a General Motors research lab points the same way. In 72 agent runs that call outside tools, all 15 sat in the wiring, not the model [3].

## By the numbers
- 140 of 140 crash runs paid twice across six frameworks' own resume paths. [1]
- 15 audited agent failures all sat in the wiring, not the model. [3]

<!-- tactical-insight -->
## What to watch

The counter-test is the finding worth carrying. All six frameworks resumed into a second charge when the answer to "was this paid?" lived in the dead job. Now put the guard on the tool itself, same agents, same crash. Every run stopped at the resume and asked a person. instead of paying again — one payment in 180 of 180 runs [1]. My reading, held loosely: the platform teams that put the guard in the tool, not the framework, are the ones who will survive fleet scale.

That guard is the saga pattern wearing a 2026 coat. An idempotency key is a stamp on an action: pay invoice 4211 once. When the same stamp arrives again, the tool answers "done" and does not pay again. A ledger records the intent before the side effect, so a dead job leaves a receipt, not a mystery. A saga splits a long task into steps that can each be undone; the undo is the compensating step. None of the six resume layers provides this, because a checkpoint saves a conversation — it is not a boundary on the outside world. Two things to track from here: whether the major platforms move approval state into a durable, searchable ledger, and whether fleet adopters start asking for exactly-once tool contracts. The Michigan audit adds a third: its misses — partial coverage, made-up tool calls answered anyway — recur across repeats and hide inside end-task scores, so line-by-line audits of agent runs are becoming what a compliance team will ask for [3].

<!-- nuanced-takeaway -->
## The catch

The crash test is a test, and it says so itself: stub models, a fake bank, one machine, a real kill. It covers the resume paths the tools themselves document, not a production outage, and its author is an independent builder. Grimm is one company's internal tool, described by an essayist who discloses the firm's Anthropic stake. It proves the fleet model exists. It is not a survey of who runs one. And a once-only guard in the tool does not make agents safe, in my view. It makes one failure class survivable. The university audit's real misses — made-up tool calls, skipped work — need trace audits that no idempotency key gives you. The boundary lives in your fabric, but so does the watching — and the follow-on reading is [your multi-agent failure has a shape](/agent-failure-topology-not-model/), because the same orchestration layer decides where your failures cluster and where your once-only guard must sit.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your MCP Bill Grows 2x–30x Per Server" -> /your-mcp-tax-2x-30x-tokens-per-turn/ [same site (aichieve.net); same category; topical overlap: agent, every, outside] Link "Your MCP Bill Grows 2x–30x Per Server" in the section where the article touches agent, every, outside. -->
<!-- internal-link hint: "68 Loops Your Runtime Never Stopped" -> /agent-loop-bound-not-a-budget/ [same site (aichieve.net); same category; topical overlap: agent, every] Link "68 Loops Your Runtime Never Stopped" in the section where the article touches agent, every. -->
<!-- internal-link hint: "Agent Safety Gate Moves to Verified State" -> /agent-safety-gate-moves-to-verified-state/ [same site (aichieve.net); same category; topical overlap: agent, approved] Link "Agent Safety Gate Moves to Verified State" in the section where the article touches agent, approved. -->
## Related reading

- [Your MCP Bill Grows 2x–30x Per Server](/your-mcp-tax-2x-30x-tokens-per-turn/) — more on Autonomous & Agentic Workflows
- [68 Loops Your Runtime Never Stopped](/agent-loop-bound-not-a-budget/) — more on Autonomous & Agentic Workflows
- [Agent Safety Gate Moves to Verified State](/agent-safety-gate-moves-to-verified-state/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources
- [1] Salah Makboul, "Crash test leaderboard: does one approved payment run twice after a crash?", measured 2026-11-30, rerun 2026-12-01 — https://salahmakboul.github.io/call4agents/leaderboard/
- [2] Patrick McKenzie, "Multiagent coding is the future", 2026-11-24 — https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/
- [3] Ajenifujah, Dong, Erol, Ghassemi-Armaki, Ozdemir, "Orchestration reliability and failure modes of tool-using LLM agents for manufacturing decision support", 2026-11-30 — https://arxiv.org/abs/2611.41691
