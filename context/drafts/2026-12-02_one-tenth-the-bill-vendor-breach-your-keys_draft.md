---
title: One-Tenth the Bill: Your Vendor's Breach, Your Keys
vertical: enterprise_build_vs_buy
kind: news
persona: eng_leader
one_big_thing: "Revolut cut its AI coding bill to one-tenth by self-hosting an open-weight model, while Notion's customers rotate access keys because an inference vendor Notion chose leaked their chat transcripts. Buying software no longer delegates the risk — it chains it."
date: 2026-12-02
slug: one-tenth-the-bill-vendor-breach-your-keys
synthesis: true
sources:
  - https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345
  - https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor
---

<!-- lead -->
On 3 November, two companies made opposite versions of the same bet. Revolut told an industry conference its AI coding bill had fallen to about one-tenth of what it paid Anthropic and OpenAI, by serving an open-weight model it owns from its own chips [1]. The same day, Notion cut its systems off from Fireworks AI, a vendor whose breach had exposed Notion users' chat transcripts — and access keys typed into them [2]. Self-hosting is now the cheap option. Buying is the one that ships you someone else's incident. The build-versus-buy question has a new unit: who owns the 3 a.m.

<!-- tldr -->
## At a glance
Engineering leaders choosing between vendor AI platforms and self-hosted models now have pricing proof on both sides. A fresh breach shows what the "buy" column quietly carries: a vendor chain you never contracted, and the rotate-your-keys notice that follows it.

<!-- tension -->
## The cheap option flipped sides
The two events land within a day of each other, and they are one calculation running both ways. Revolut's AI operations lead, David Abitbol, described the build path. Revolut says it started with an open-weight model from Z.ai, a Chinese lab, then served a newer version of that model on 56 graphics processors to roughly 2,000 engineers [1]. Revolut says the blended cost came to $0.30 per million tokens — about a tenth of what it had paid Codex and Claude Code — with "the frontier is the exception" [1]. Notion's notice shows the buy path's failure mode. The attacker never touched Notion's own systems. They reached Fireworks, the inference vendor Notion had chosen to run its open-weight models. Notion says fewer than 1% of workspaces may have had transcripts exposed [2][3].

The timeline shows why the risk is chained, not owned. Fireworks told Notion on 2 November that a small dataset had been accessed; Notion says it turned out to be synthetic test data [3]. By the morning of 3 November Notion had cut all data flows. On 4 November Fireworks erased everything Notion had stored there [2]. Then the incident widened. Fireworks flagged possible customer-data access on 6 November and confirmed it on 8 November [3]. By 11 and 12 November, Notion had revoked the exposed Notion keys and returned the third-party keys found in users' messages to the vendors that issued them [4]. The mechanism underneath is simple. When you buy an AI feature, you buy its inference supply chain too. Your sensitive text transits a company your procurement team never vetted. That pools the vendor's cost: one system serves many buyers. And it scatters the buyer's risk: the blast radius lands on your keys, not theirs. That is why we argued earlier that 23 of 26 AI builds saved nothing. The math has to be done per dependency, not per category [5].

## By the numbers
- **$0.30 per million tokens:** Revolut's blended self-hosted model cost, about one-tenth of its prior spend [1]
- **56 graphics processors:** the fleet serving the model to roughly 2,000 engineers as the default [1]
- **Under 1% of workspaces:** Notion's upper bound on workspaces possibly affected through Fireworks [3]

<!-- tactical-insight -->
## Where this bites
The teams closest to this are not choosing build or buy wholesale. They are choosing it per dependency, and pricing who owns the failure. Revolut kept the frontier tools, but only on an exception list, after running them under strict budgets because engineers were spending $1,000 to $10,000 a month without proportional return [1]. Notion went the other way: it turned off its Insights feature, stopped serving open-weight models through Fireworks, and spent the following weeks pushing exposed keys back to their issuing vendors [2][4]. What the desk is watching now: whether disclosure pages name the full vendor chain up front. Notion's notice tells you which vendor was reached, but not who else sits inside that vendor's own stack [2]. The buyers who press that question — who runs your inference, and what happens to our data on your worst day — are pricing the answer into the subscription.

<!-- nuanced-takeaway -->
## The catch
Self-hosting is cheap only once you carry the scale that makes it cheap. Revolut's 56-chip fleet serves roughly 2,000 engineers, and its headline speed gains are the bank's own measurements, not an audit [1]. Not every buyer has that scale, and the flat bill can hide the platform-engineering salary line under it. One breach did not make every vendor a hazard, either. It made the vendor chain a question you can now price — and Revolut is an EU-regulated bank that answered it by owning the stack [1]. In my view the honest unit for 2026 is per-dependency ownership: for each one, name whose pager fires. Buy only where you can accept that the failure will be someone else's procurement, and your keys.

## Related reading
<!-- internal-links -->

## Sources
- [1] Connor Jones, "British fintech Revolut slashes AI coding costs 10x by cutting out Claude and going self-hosted" — https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345
- [2] Notion, "Notice about the Fireworks AI incident that may impact some Notion workspaces" — https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor
- [3] Relay, "Fireworks AI breach may have exposed some Notion AI chat transcripts, Notion says" — https://onthewire.ai/article/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts-notion-says
- [4] HackTrack, "Fireworks AI breach exposed some Notion AI chat transcripts" — https://hacktrack.io/blog/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts
- [5] Giniloh, "AI Build vs Buy: 23 of 26 Builds Saved Nothing" — https://aichieve.net/23-of-26-builds-saved-nothing/
