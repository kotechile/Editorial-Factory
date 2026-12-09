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
An approved payment ran twice in every counted crash across six agent toolkits. The same month, the loudest practitioner essay of the moment puts "2–100+ Claudes in a devbox," all talking to each other. The fleet is scaling into a hole its own resume paths hold open. The fix is an old pattern most agent teams have not imported yet.

<!-- tldr -->
## At a glance
A crash-test leaderboard killed an agent job right after a person approved one payment, then resumed it the way each toolkit documents. All six paid twice, in 140 of 140 runs. For architects building multi-agent fleets, the once-only guarantee now has to come from the fabric, not the framework.

<!-- tension -->
## The fleet arrives before exactly-once does

Start with the test, because it is small and its dates matter. On November 30, a crash-test leaderboard published a simple scenario: a person approves one payment, the tool pays, the process is killed before the framework saves its progress, and a new process resumes the way the framework's own documentation says to. A rerun on December 1 gave the same answer. The runs were counted from 545 published files on one machine [1].

Every crash run paid twice. Every no-crash control run paid once. That is 140 out of 140, each way, across six frameworks — LangGraph, Pydantic AI, the OpenAI Agents SDK, Google ADK, Microsoft Agent Framework and the Claude Agent SDK [1]. The test is not sabotage. It follows the resume path each tool tells you to follow, and that path is a retry: the new process asks the model what to do next, the model does not know the payment already happened, and the bank gets a second charge.

The same week, Patrick McKenzie called multiagent coding "as much of a paradigm shift as LLMs coding." He described Grimm, a hedge fund's internal orchestrator: "2–100+ Claudes in a devbox. They can talk to each other." The labs, he notes, have not shipped good tools for this yet, so the early adopters wire it themselves [2].

I read those two facts as one fact. One agent with one approval and a broken resume means one duplicate charge. A fleet of a hundred agents holds hundreds of approvals — invoices, provisioned servers, sent notices — and the same lost state scales with it. A third source points the same direction: a University of Michigan audit published November 30, run with a General Motors research lab, traced 72 agent runs that call outside tools and found all 15 failures sat in the orchestration layer, not the model [3].

## By the numbers
- **140 of 140 crash runs paid twice:** each framework's documented resume re-ran the approved payment after the kill [1]
- **180 of 180 runs paid once:** same agents, same crash, with a guard on the tool itself — the resume stopped and asked a person [1]
- **545 run files:** the test publishes every run it counted, measured 2026-11-30, rerun 2026-12-01 [1]
- **2–100+ agents in one devbox:** the fleet scale one hedge fund already runs behind its own walls [2]
- **15 of 15 failures in orchestration:** where tool-using agents break, per the Michigan trace audit [3]

<!-- tactical-insight -->
## What to watch

The counter-test is the finding worth carrying. All six frameworks resumed into a second charge while the answer to "was this paid?" lived only inside the dead job. Then the test author moved the guard out of the framework and onto the tool itself. Same agents, same crash — and the resume stopped, asked a person, and paid once in 180 of 180 runs [1].

That guard is an idempotency key, and it is the plain answer for anyone running a fleet. An idempotency key is a stamp on an action: pay invoice 4211 once. The tool records the stamp before it touches the bank. When the same stamp arrives again — as it will after a crash — the tool answers "done" and pays nothing. Write the intent to a ledger before the side effect, and a dead job leaves a receipt instead of a mystery. The fuller version is the saga pattern: split a long task into steps, and give each step an undo, called a compensating transaction, so a failure halfway through reverses what already happened instead of doubling it. None of the six resume layers provides any of this, because a checkpoint saves a conversation — it is not a boundary on the outside world.

What I am watching next is whether the platforms move approval state into a durable ledger, and whether fleet adopters start demanding exactly-once tool contracts. The Michigan audit adds a third item: its failures — partial task coverage, invented tool calls that got answered anyway — recur across repeated runs and hide inside end-task scores. Line-by-line trace audits of agent runs are becoming what a compliance team will ask for [3].

<!-- nuanced-takeaway -->
## The catch

The crash test is a test, and it says so itself: stub models, a fake bank, one machine, a real kill. It covers the resume paths the tools document, not a production outage, and its author is an independent builder. Grimm is one company's internal tool, described by an essayist who discloses the firm's Anthropic stake — proof the fleet model exists, not a survey of who runs one.

And a once-only guard in the tool does not make agents safe, in my view. It makes one failure class survivable. The Michigan audit's real misses — invented tool calls, skipped work — need trace audits that no idempotency key provides. The boundary lives in your fabric. So does the watching.

## Sources
- [1] Salah Makboul, "Crash test leaderboard: does one approved payment run twice after a crash?", measured 2026-11-30, rerun 2026-12-01 — https://salahmakboul.github.io/call4agents/leaderboard/
- [2] Patrick McKenzie, "Multiagent coding is the future", 2026-11-24 — https://www.kalzumeus.com/2026/11/25/multiagent-coding-is-the-future/
- [3] Ajenifujah, Dong, Erol, Ghassemi-Armaki, Ozdemir, "Orchestration reliability and failure modes of tool-using LLM agents for manufacturing decision support", 2026-11-30 — https://arxiv.org/abs/2611.41691
