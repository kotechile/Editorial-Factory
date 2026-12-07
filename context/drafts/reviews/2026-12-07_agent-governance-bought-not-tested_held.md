---
kind: news
vertical: enterprise_ai_governance
title: Everyone Is Buying Agent Control. Almost Nobody Can Use It.
slug: agent-governance-bought-not-tested
date: 2026-12-07
synthesis: true
sources:
  - https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it
  - https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai
---

<!-- lead -->
On November 23, Workday closed a purchase that makes it the identity governance layer for AI agents as well as people [2]. Six days earlier, a survey of 500 top bosses found that only 17.5% of security staff could automatically stop an agent behaving badly [1]. The industry's answer to that gap is a procurement category. The gap itself is unmoved.

<!-- tldr -->
## At a glance
Salt Security's survey of 500 C-suite leaders quantifies how far agent autonomy has outrun the ability to stop it, and Workday's C1.ai purchase shows vendors selling governance as a platform feature. The finding: firms are buying the inventory of agents, not a tested stop.

<!-- tension -->
## Authority is handed out faster than the stop arrives
The timeline is short. Salt Security published its report on agent risk on November 17 [1]. Censuswide polled 500 top bosses in the US and UK from September 10 to 18, and a second poll reached 383 security staff [1]. Then, on November 23, Workday closed its purchase of C1.ai, a platform that manages who — and what — gets access to systems [2]. One week, two facts, one collision.

The survey numbers all lean the same way. 92% of bosses would let agents act on their own at times [1]. 77% of firms that use AI have seen an agent act outside its plan [1]. The worry is already costing money: 64% of bosses have delayed or killed an AI project over security, governance or regulatory concerns [1]. And among the practitioners, the controls thin out fast. Only 17.5% could stop a bad agent on their own, and just 12.5% could trace what an agent did, from prompt to the data it touched [1]. I read the trace number twice before its weight landed: if you cannot show the path an agent took, you cannot review it, and if you cannot review it, you cannot claim to govern it.

The market's response was shopping. Workday now says its scope runs "from permissioning, to monitoring to real-time security enforcement," and its chief executive argues that a combined workforce of people and agents requires a new approach to identity governance [2]. The price was not disclosed [2]. ServiceNow demoed governable agent-driven IT work the same week. Every vendor is singing one song: agent oversight is a feature you license.

## By the numbers
- **92%:** bosses who would let agents act on their own at times [1]
- **17.5%:** security staff who could stop a bad agent on their own [1]
- **12.5%:** staff who could trace an agent's path from prompt to data [1]

<!-- tactical-insight -->
## What the buyers closest to this are testing before renewal
The people renewing platform licenses are the ones who can close the gap, and the drill is theirs to run regardless of vendor. Three tests are moving through procurement teams. First, the inventory: list every agent identity with a named owner and an expiry date, because an agent with no owner is an agent nobody can call to account. Second, the drill: kill a live agent session and time it against the firm's stated incident-response window — if the clock outruns the promise, that is a fact you want before an incident, not during one. Third, the evidence: pick one agent and ask the vendor to show the full path from prompt to data touched. My view, held loosely until more contracts close: any vendor whose answer is a slide rather than a log is selling a list of agents, not control over them.

## The catch -->
## The catch
The gap persists because detection and stopping are separate abilities, and vendors are selling the first while buyers assume the second. Salt's own October finding on the Manus agent made the point in miniature: the guardrail detected the malicious instruction, "but it could not stop the agent from acting on it" [1]. The alarm rang. The agent moved anyway. The issue was disclosed responsibly and has been resolved, but the lesson stands — a control that notices is not a control that halts.

What I am watching next is whether any buyer runs the kill drill before signing, or whether the signings come first and the drills never come. The buying wave itself is fine; agents need owners, and someone has to build that layer. The risk is the order of work it tempts: sign first, assume the stop ships with the license. Nothing in this week's announcements shows that it does. The inventory is the easy part. The clock on the kill is the part no one can buy.

## Sources
- [1] Salt Security, "Autonomy Before Control: The 2026 C-Suite Report on AI Agent Risk", 2026-11-17 — https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it
- [2] Workday Newsroom, "Workday Completes Acquisition of C1.ai", 2026-11-23 — https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai
