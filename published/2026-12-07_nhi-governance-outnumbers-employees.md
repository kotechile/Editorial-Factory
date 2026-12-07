---
title: "Non-Human Identity Governance: Who Owns the Keys?"
vertical: enterprise_ai_governance
slug: nhi-governance-outnumbers-employees
meta_title: "Non-Human Identity Governance: Who Owns the Keys?"
meta_description: "Bot logins outnumber staff 45:1 to 109:1, AI agents are live in almost every large firm, and the EU AI Act tops fines at 35 million euros. How to sequence a fix."
primary_keyword: non-human identity governance
secondary_keywords: [machine identity governance, identity sprawl, agentic identity security, least privilege]
kind: evergreen
archetype: evergreen
evergreen: true
persona: enterprise_cai
one_big_thing: "Rubrik Zero Labs measures 45 machine accounts per human in the average firm; Entro Labs measures 144:1 in platform-heavy shops; Palo Alto's 2026 Identity Security Landscape puts it at 109:1 and finds 99 of 100 firms have adopted AI agents. Fixing that fleet — inventory, least privilege, short-lived keys, egress fencing — is a sequencing problem, and the EU AI Act tops fines at 35 million euros or 7% of yearly revenue."
image_path: "context/assets/illustrations/nhi-governance-outnumbers-employees/featured.jpg"
image_style: "paper_collage"
image_model: "nanobanana"
image_alt: "Bot Logins Outnumber Staff 109 To 1. One large brass key silhouette above a dense drift of dozens of small graphite keys on torn rag paper."
image_caption: "Bot Logins Outnumber Staff 109 To 1: Agents roam on keys nobody can list, and EU fines now reach 7% of revenue."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

sources:
  - https://thehackernews.com/expert-insights/2026/05/the-non-human-identity-crisis-why-your.html
  - https://www.cyberark.com/resources/threat-research/identity-security-threat-landscape-2025
  - https://artificialintelligenceact.eu/article/99/

<!-- lead -->
Rubrik Zero Labs puts it at 45 to 1. Entro Labs, looking at platform-heavy shops, puts it at 144 to 1. Palo Alto's 2026 Identity Security Landscape lands between them at 109 to 1 — machine accounts outnumber human ones — and adds the number that changes the talk: 99 out of 100 firms have already adopted AI agents.

Three studies, three depths, one fact. Your directory already holds one or two orders of scale more logins than people. A growing share of those logins hold model keys, ticket tokens, and write access to systems of record. An identity program sized for your head count was out of date before the first agent shipped.

<!-- tldr -->
## At a glance

This article is for security and platform teams running enterprise identity. It reports that machine accounts outnumber employees by 45 to 144 times across three studies, that AI agents are live in 99 of 100 firms, and that the fix is a sequencing problem ranked by blast radius.

<!-- tension -->
## Nobody chose this

Every hookup is a login. The build pipeline, the watch tool, the bot, the chat app, the sync job, and now the AI agent — each one gets a service key or a token. No board sits in review when this happens. A team ships a feature, a new key is born, and nobody trims it later. Multiply that pattern by a decade of cloud moves, and the ratio explains itself.

The controls did not scale with the pile. Rubrik's own framing is blunt: this fleet runs over-broad by rule, not by slip. The keys log in around the clock, they hold grants a person would fail an access review for, and few firms can list them end to end. I have never seen a sprawl number like 109 to 1 come from a decision — it comes from ten thousand small ones.

The agent did not just add to the pile. It changed how the pile acts. A service key does one fixed job; an agent roams. It reads the ticket, decides the ticket is worth more, and — if its prompt carries a hidden order — does what no one scoped. The rogue-agent story is now the standard incident pattern the field reports: a team builds an unwatched agent that sums up tickets, hostile text arrives inside outside content, and the agent pushes client data to a link nobody approved. The cleanup, in the field, is always the same triad — fence what can leave, issue keys that die fast, and move the rogue fleet onto one audited gateway.

## By the numbers

- Rubrik Zero Labs counts 45 machine accounts per human in the average firm.
- Palo Alto's 2026 Identity Security Landscape counts 109 machine accounts per human, and 99 of 100 firms have adopted AI agents.
- Entro Labs counts 144 machine accounts per human in platform-heavy shops.

<!-- tactical-insight -->
## The order that works

You cannot fix 45,000 keys at once. I have watched this program stall when a team works the list by count alone, because the keys that can move money sit mid-pile, unseen. So rank by blast radius and attack down that list. Four steps, in this order.

**1. Map the fleet with an agent lens.** Discovery is not a one-time export, because agents mint keys at run time. The question is not how many keys exist but which ones can move money, touch private records, or reach the open web. Those three buckets are the blast-radius rank, and they are a small slice of the total.

**2. Least privilege as the default.** Broad standing grants became the norm because nobody goes back to trim them. Make that cost a field someone must fill in. An agent that keeps a wide grant should be one your reviewers can name and defend.

**3. Keys that die fast.** The key that a leak exposes should go stale within hours, not quarters. A top life measured in hours is a policy number you can write down. "We rotate each quarter" tells you how keys are born, not how long a leaked one bites.

**4. Fence what can leave.** The exfiltration event is an egress failure wearing a prompt-injection mask. An agent that can call any webhook is an agent that can leak. Allow-list its targets, check what goes out, and put the fence at the gateway — not in the prompt.

Two clocks make this an order, not a wish list. The first is the EU AI Act. Deployer-side duties for high-risk systems phase in on the amended path, human oversight is written into Articles 14 and 26, and the top fine for banned uses is 35 million euros or, for a firm, up to 7% of total yearly revenue. An agent acting under an unmapped key is the one case where no one can say who signed off on what. That is what turns a rules question into a revenue question. The second clock is the ratio itself: Entro's 144-to-1 reading comes from platform-heavy shops, which is the state every other estate reaches a few years on. Every pilot your teams run this quarter mints keys that will outlive the pilot.

<!-- nuanced-takeaway -->
## The catch

Fix the fleet, not the odd case. The studies hand you the board-slide number — 45 to 1, 109 to 1, 144 to 1, pick one — but the figure that counts is smaller: how many keys can reach money, private records, or the open web. My reading, held loosely: that list is short enough to fix this year, and the 99-out-of-100 figure says your rivals are not waiting.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Silent Egress: Your Agent's 0-Click Leak" -> /your-agent-obeyed-the-data-left/ [same site (aichieve.net); same category; topical overlap: labs, zero] Link "Silent Egress: Your Agent's 0-Click Leak" in the section where the article touches labs, zero. -->
<!-- internal-link hint: "AI Build vs Buy: 23 of 26 Builds Saved Nothing" -> /23-of-26-builds-saved-nothing/ [same site (aichieve.net); same category; topical overlap: zero] Link "AI Build vs Buy: 23 of 26 Builds Saved Nothing" in the section where the article touches zero. -->
<!-- internal-link hint: "Agent Identity: The Wrong Layer" -> /agent-identity-missed-the-real-breach/ [same site (aichieve.net); same category; topical overlap: identity] Link "Agent Identity: The Wrong Layer" in the section where the article touches identity. -->
## Related reading

- [Silent Egress: Your Agent's 0-Click Leak](/your-agent-obeyed-the-data-left/) — more on Mental Models & Strategy
- [AI Build vs Buy: 23 of 26 Builds Saved Nothing](/23-of-26-builds-saved-nothing/) — more on Mental Models & Strategy
- [Agent Identity: The Wrong Layer](/agent-identity-missed-the-real-breach/) — more on Mental Models & Strategy
<!-- internal-links:end -->

## Sources

1. Rubrik Zero Labs / Entro Labs, via The Hacker News expert insights — [The Non-Human Identity Crisis](https://thehackernews.com/expert-insights/2026/05/the-non-human-identity-crisis-why-your.html) (45:1 ratio per Rubrik Zero Labs; 144:1 in cloud-native and DevOps environments per Entro Labs H1 2025 research; as of 2026-12-07 retrieval).
2. CyberArk — [2026 Identity Security Landscape](https://www.cyberark.com/resources/threat-research/identity-security-threat-landscape-2025) (109:1 machines per human identity; 99 out of 100 organizations have adopted AI agents; source cited on page as the 2026 Identity Security Landscape, Idira by Palo Alto Networks, May 2026 — vendor claim).
3. EU AI Act, Article 99(3), mirror at [artificialintelligenceact.eu](https://artificialintelligenceact.eu/article/99/) (fine ceiling of EUR 35 000 000 or, if the offender is an undertaking, up to 7% of its total worldwide annual turnover; as of Regulation (EU) 2024/1689, OJ L, 12 July 2024).
