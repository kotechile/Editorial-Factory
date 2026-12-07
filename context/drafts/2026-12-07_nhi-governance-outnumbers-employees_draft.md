---
title: "Your Identity Stack Outnumbers Your Employees 45 to 1"
vertical: enterprise_ai_governance
meta_title: "Your Identity Stack Outnumbers Your Employees 45 to 1"
meta_description: "Bot logins outnumber staff 45:1 to 109:1, AI agents are live in almost every large firm, and the EU AI Act tops fines at 35 million euros. How to sequence a fix."
primary_keyword: non-human identity governance
secondary_keywords: [machine identity governance, identity sprawl, agentic identity security, least privilege]
kind: evergreen
archetype: evergreen
evergreen: true
persona: enterprise_cai
one_big_thing: "Rubrik Zero Labs measures 45 machine accounts per human in the average firm; Entro Labs measures 144:1 in platform-heavy shops; Palo Alto's 2026 Identity Security Landscape puts it at 109:1 and finds 99 of 100 firms have adopted AI agents. Fixing that fleet — inventory, least privilege, short-lived keys, egress fencing — is a sequencing problem, and the EU AI Act tops fines at 35 million euros or 7% of yearly revenue."
---

Rubrik Zero Labs puts it at 45 to 1. Entro Labs, looking at platform-heavy shops, puts it at 144 to 1. Palo Alto's 2026 Identity Security Landscape lands between them at 109 to 1 — machine accounts outnumber human ones — and adds the number that changes the talk: 99 out of 100 firms have already adopted AI agents.

Three studies, three depths, one fact. Your directory already holds one or two orders of scale more logins than people. A growing share of them hold model keys, ticket tokens, and write access to systems of record. A program sized for your head count was out of date before the first agent shipped.

## Nobody chose this

Every hookup is a login. The build pipeline, the watch tool, the bot, the chat app, the sync job, and now the AI agent — each gets a service key or a token. No board sits in review when this happens. A team ships a feature and a new key is born. Multiply by a decade of cloud moves and the ratio explains itself.

The controls, though, did not scale with it. Rubrik's own framing is blunt: this fleet runs over-broad by rule, not by slip — the keys log in around the clock, hold grants a person would fail an access review for, and few firms can list them end to end.

The agent did not just add to the pile. It changed how the pile acts. A service key does one fixed job. An agent roams. It reads the ticket, decides the ticket is worth more, and — if its prompt carries a hidden order — does what no one scoped. The rogue-agent story is now the standard incident pattern the field reports: a team builds an unwatched agent that sums up tickets, hostile text arrives inside outside content, and the agent pushes client data to a link nobody approved. The cleanup, in the field, is always the same triad: fence what can leave, issue keys that die fast, and move the rogue fleet onto one audited gateway.

## The order that works

You cannot fix 45,000 keys at once. I have watched this program stall when a team works the list by count alone — the keys that can move money sit mid-pile, unseen. So I rank by blast radius and attack down that list. Four steps, in this order:

**1. Map the fleet with an agent lens.** Discovery is not a one-time export; agents mint keys at run time. The question is not how many keys exist but which ones can move money, touch private records, or reach the open web. Those three buckets are your blast-radius rank, and they are a small slice of the total.

**2. Least privilege as the default.** Broad standing grants became the norm because no one goes back to trim them. Make that cost a field someone must fill in. An agent that keeps a wide grant should be one your reviewers can name and defend.

**3. Keys that die fast.** The key that a leak exposes should go stale within hours, not quarters. A top life measured in hours is a policy number you can write down. "We rotate each quarter" tells you how keys are born, not how long a leaked one bites.

**4. Fence what can leave.** The exfil event is an egress failure wearing a prompt-injection mask. An agent that can call any webhook is an agent that can leak. Allow-list its targets, check what goes out, and put the fence at the gateway — not in the prompt.

## Why this cannot slip a year

Two clocks run. The first is the EU AI Act. Deployer-side duties for high-risk systems phase in on the amended path, human oversight is written into Articles 14 and 26, and the top fine for banned uses is 35 million euros or, for a firm, up to 7% of total yearly revenue. An agent acting under an unmapped key is the one case where no one can say who signed off on what. That is what turns a rules question into a revenue question.

The second clock is the ratio itself. Entro's 144-to-1 reading comes from platform-heavy shops — the state every other estate reaches a few years on. Every pilot your teams run this quarter mints keys that will outlive the pilot.

## The takeaway

Fix the fleet, not the odd case. Map by blast radius first. Make broad standing grants the odd case with a name on it. Cap key life in hours. Fence what leaves at the gateway. The studies hand you the board-slide number — 45 to 1, 109 to 1, pick one — but the figure that counts is smaller: how many keys can reach money, private records, or the open web. That list is short enough to fix this year, and the 99-out-of-100 figure says your rivals are not waiting.
