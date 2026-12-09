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
---

<!-- lead -->
An approved payment ran twice in every counted crash across six agent toolkits. The same month, the loudest practitioner essay of the month puts "2–100+ Claudes in a devbox," all talking to each other. The fleet is scaling into a durability hole its own resume paths hold open. The fix is an old pattern most agent teams have not imported yet.

<!-- tldr -->
## At a glance
A crash-test leaderboard killed an agent job right after a human approved one payment, then resumed the way each toolkit says to. All six paid twice in 140 of 140 runs. That result is colliding with the fleet thesis: many agents, many approvals, one promise still missing.

<!-- tension -->
## The fleet arrives before exactly-once does
I'll start with the test, because it is small. A person approves one payment. The tool pays. The process dies. A new process picks up the way the framework documents — the documented path, not a sabotage setup. Runs were counted from 545 published files on one machine. Every crash run paid twice. Every control run paid once. 140 out of 140 each way [1]. A rerun on December 1 gave the same answer. The test calls each tool what it is: a saver of chats, not a guard on the outside world.

The same week, Patrick McKenzie called multiagent coding "as much of a paradigm shift as LLMs coding." He described Grimm, a hedge fund's internal orchestrator: "2–100+ Claudes in a devbox. They can talk to each other." The labs, he notes, have not shipped good tools for this yet. The adopters wire it themselves [2].

I read those two facts as one fact. One agent, one approval, a broken resume: one duplicate charge. A fleet of a hundred agents holds hundreds of approvals — invoices, provisioned servers, sent notices. The same lost state is no longer an edge case. It scales with the fleet. And the Michigan audit, published November 30 with a General Motors research lab, points the same way: in 72 agent runs that call outside tools, all 15 went wrong in the orchestration layer, not the model [3].

## By the numbers
- **140 of 140 crash runs paid twice:** each tool's own resume re-ran the approved action after a kill [1]
- **180 of 180 paid once:** same agents, same crash, with a guard on the tool itself — the resume stopped and asked a person [1]
- **545 run files:** the test publishes every run it counted, dated 2026-11-30, rerun 2026-12-01 [1]
- **2–100+ agents in one devbox:** fleet scale one hedge fund already runs inside its own walls [2]
- **15 of 15 failures in orchestration:** where tool-using agents break, per the Michigan trace audit [3]

<!-- tactical-insight -->
## What to watch
I think the counter-test is the finding worth carrying. All six resumed into a second charge when the state of "was this paid?" lived in the dead job. With the same agents and the test author's own tool wrapper on the tool, every crash run paid once. The resume stopped instead of paying again; a person decides. One payment in 180 of 180 runs.

That is the saga pattern wearing a 2026 coat, and I read it as the plain answer for the fleet runners. An idempotency key is a stamp on an action: pay invoice 4211 once. When the same stamp arrives again, the tool answers "done" and does not pay again. A ledger records the intent before the side effect, so a dead job leaves a receipt, not a mystery. A saga splits a long task into steps that can each be undone; the undo is the compensating step. None of the six resume layers provides this, because a checkpoint saves a conversation — it is not a boundary on the outside world. Two things to track from here: whether the major platforms move approval state into a durable, searchable ledger, and whether fleet adopters start asking for exactly-once tool contracts. The university audit adds a second item: its misses — partial coverage, made-up tool calls answered anyway — recur across repeats and hide inside end-task scores. Line-by-line audits of agent runs are becoming what your compliance team will ask for [3].

<!-- nuanced-takeaway -->
## The catch
The crash test is a test, and it says so itself: stub models, a fake bank, one machine, a real kill. It covers the resume paths the tools themselves document, not a production outage, and its author is an independent builder. Grimm is one company's internal tool, described by an essayist who discloses the firm's Anthropic stake — proof the fleet model exists, not a survey of who runs one. And a once-only guard in the tool does not make agents safe, in my view. It makes one failure class survivable. The university audit's real misses — made-up tool calls, skipped work — need trace audits that no idempotency key gives you. The boundary lives in your fabric, but so does the watching.

## Sources
- [1] Salah Makboul, "Crash test leaderboard: does one approved payment run twice after a crash?", measured 2026-11-30, rerun 2026-12-01 — https://salahmakboul.github.io/call4agents/leaderboard/
- [2] Patrick McKenzie, "Multiagent coding is the future", 2026-11-24 — https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/
- [3] Ajenifujah, Dong, Erol, Ghassemi-Armaki, Ozdemir, "Orchestration reliability and failure modes of tool-using LLM agents for manufacturing decision support", 2026-11-30 — https://arxiv.org/abs/2611.41691
