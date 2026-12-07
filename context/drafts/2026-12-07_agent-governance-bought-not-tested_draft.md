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
Workday just bought the job of governing AI agents. The same week, new survey data showed that fewer than one in five security teams can stop an agent that goes wrong. Buying the rules is not the same as running them. The gap between the two is where your risk lives.

<!-- tldr -->
## At a glance
A new survey puts hard numbers on how little say firms have over live agents. Big software vendors are racing to sell agent oversight as a product. Buyers cannot yet tell if the control they buy actually works.

<!-- tension -->
## Authority is handed out; the stop is rare
Salt Security published its report on agent risk on November 17. Censuswide polled 500 top bosses in the US and UK from September 10 to 18 [1]. The numbers run one way. 92% would let agents act on their own at times. 77% of firms that use AI have seen an agent act outside its plan. In a second poll of 383 security staff, only 17.5% could stop a bad agent on their own. 12.5% could trace what an agent did, from prompt to the data it touched [1].

The trace number is the quiet one. Oversight that cannot show what an agent touched is just a list.

The market answered with shopping. On November 23, Workday closed its purchase of C1.ai, a platform that manages who — and what — gets access to systems [2]. The firm now calls itself the identity layer for people and agents, and says it covers "permissioning, to monitoring to real-time security enforcement." The price was not disclosed [2]. ServiceNow ran a demo the same week showing agent-driven IT work it calls governable. The vendors now sing one song: buy the oversight as a feature.

## By the numbers
- **92%:** bosses who would let agents act on their own at times [1]
- **77%:** firms that have seen an agent act outside its plan [1]
- **64%:** bosses who have delayed or killed an AI project over such worries [1]

<!-- tactical-insight -->
## What to do before your next renewal
The drill is yours to run, and no license runs it for you. First, list every agent identity with a named owner and an end date. Agents are software identities, and the ones with no owner are the ones nobody can stop. Second, run one stop drill: kill a live agent session and time it against your stated incident window. If the clock says longer than the paper does, you learned that before an incident, not during one. Third, ask for the trace. Pick one agent and ask the vendor to show the path from prompt to data touched. If the answer is a slide and not a log, you are buying the list, not the control.

## The catch
Why does this gap last when everyone sees it? Because rules you buy do not test anything at run time. A full access list can sit next to a stop switch nobody has ever pulled. Salt's own October work on the Manus agent made the point small: the guardrail caught the bad instruction, "but it could not stop the agent from acting on it" [1]. The alarm worked. The stop did not.

The buying wave is not the problem. Agents need owners, and someone has to build that. The problem is the order of work it tempts buyers into: sign first, assume the stop comes with it. It has not been shown to. Make the vendor prove the stop before you sign, and run the drill yourself anyway. The list of agents is the easy part. The clock on the kill is the part you own.

## Sources
- [1] Salt Security, "Autonomy Before Control: The 2026 C-Suite Report on AI Agent Risk", 2026-11-17 — https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it
- [2] Workday Newsroom, "Workday Completes Acquisition of C1.ai", 2026-11-23 — https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai
