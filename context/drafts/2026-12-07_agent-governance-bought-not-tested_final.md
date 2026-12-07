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
Workday just bought the job of governing AI agents. The same week, survey data showed that fewer than one in five security teams can stop an agent that goes wrong. Buying the rules is not the same as running them, and the gap between the two is where the risk sits.

<!-- tldr -->
## At a glance
A survey of top bosses puts hard numbers on how little control firms have over live AI agents, while big software vendors race to sell agent oversight as a licensed product. The piece argues that buying governance is not the same as testing it.

<!-- tension -->
## Authority is handed out; the stop is rare
Salt Security published its report on agent risk on November 17 [1]. Censuswide, a research firm, polled 500 top bosses in the US and UK from September 10 to 18, and the numbers all run one way. 92% of those bosses would let agents act on their own at least some of the time. 77% of firms that use AI have already seen an agent act outside its plan. And 64% have delayed or killed an AI project over such worries [1].

Then the report drops to the people who would have to clean up the mess. In a second poll of 383 security staff, only 17.5% could stop a bad agent on their own, and just 12.5% could trace what an agent did, from prompt to the data it touched [1]. I read those two numbers twice before the shape of them landed: nearly every firm hands agents authority, and roughly one in five can pull the plug.

The trace number is the quiet one, and it matters more than the stop. Oversight that cannot show what an agent touched is just a list of names.

The market answered with shopping. On November 23, Workday closed its purchase of C1.ai, a platform that manages who — and what — gets access to systems [2]. The firm now calls itself the identity governance layer for people and agents, with scope it describes as "from permissioning, to monitoring to real-time security enforcement" [2]. The price was not disclosed [2]. ServiceNow ran a demo the same week showing agent-driven IT work it calls governable. The vendors sing one song: buy the oversight as a feature of the platform you already pay for.

## By the numbers
- **64%** of bosses have delayed or killed an AI project over governance worries [1]
- **12.5%** of security staff can trace an agent's full path from prompt to data
- **17.5%** of security staff can stop an agent behaving unexpectedly on their own

<!-- tactical-insight -->
## What I'd watch: the drill, not the license
The people closest to this problem are the buyers mid-renewal, and what answers the open question next is a test, not a purchase. My own checklist, run before any platform renewal: list every agent identity with a named owner and an expiry date, because agents are software identities and the ones with no owner are the ones nobody can stop — [named, not stopped](/agents-names-not-brakes/) is the pattern to avoid. Then run one containment drill — kill a live agent session and time it against your stated incident window. If the clock says longer than the policy does, you learned that before an incident rather than during one. Last, pick one agent and ask the vendor to show the path from prompt to data touched. If the answer is a slide rather than a log, you are buying the list, not the control. And the drill is yours to run regardless of which platform the agents arrived inside.

## The catch
Why does the gap last when everyone can see it? Because rules you buy do not test anything at run time. A complete access list can sit comfortably next to a stop switch nobody has ever pulled. Salt's own October work on the Manus agent made the point in miniature: the guardrail caught the malicious instruction, "but it could not stop the agent from acting on it" [1]. The alarm worked. The stop did not.

I think the buying wave itself is fine — agents need owners, and someone has to build that layer. The trap is the order of work it tempts buyers into: sign first, assume the stop comes with the license. Nothing in the data shows that it does. Make the vendor prove the stop before you sign, and run the drill yourself anyway. The list of agents is the easy part. The clock on the kill is the part you own.

## Sources
- [1] Salt Security, "Autonomy Before Control: The 2026 C-Suite Report on AI Agent Risk", 2026-11-17 — https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it
- [2] Workday Newsroom, "Workday Completes Acquisition of C1.ai", 2026-11-23 — https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai

<!-- internal-links -->
