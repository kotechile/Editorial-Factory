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
  - https://www.theregister.com/ai-and-ml/2026/11/03/revolut-glm-self-hosted/
  - https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor
---

<!-- lead -->
On 3 November, two companies made opposite versions of the same bet. Revolut, the British fintech, told an AI engineering conference in New York that its coding bill had fallen to about one-tenth of what it paid Anthropic and OpenAI, by running an open-weight model — a model whose weights anyone can download and host — on its own chips [1]. The same day, Notion, the workspace app, cut its systems off from Fireworks AI, a vendor whose breach had exposed its users' chat transcripts, along with the access keys typed into them [2]. Self-hosting is now the cheap option. Buying is the one that ships you someone else's incident. The build-versus-buy question has a new unit: who owns the 3 a.m. call.

<!-- tldr -->
## At a glance
Engineering leaders weighing vendor AI against self-hosted models now have fresh pricing proof on one side, and a vendor breach on the other. The lesson: buying an AI feature buys its supply chain too, keys included.

<!-- tension -->
## The cheap option flipped sides
The two events land within a day of each other, and they are one calculation running both ways. Revolut's AI operations lead, David Abitbol, described the build path in his talk, reported by The Register [1]. The bank started with GLM, the open-weight model family from Chinese lab Z.ai, then served its successor on 56 graphics processors to roughly 2,000 engineers [1]. The blended cost came to $0.30 per million tokens — a token being roughly a word fragment, the unit AI vendors bill by — about a tenth of what the bank had paid for Codex and Claude Code [1]. Notion's notice shows the buy path's failure mode. The attacker never touched Notion's own systems. They reached Fireworks, the inference vendor — the company paid to run the model and return answers — that Notion had chosen to power its Insights feature [2]. Notion says fewer than 1% of workspaces may have had transcripts exposed [3].

The timeline shows why the risk is chained, not owned. Fireworks told Notion on 2 November that a small dataset had been accessed, which turned out to be synthetic test data [3]. By the morning of 3 November, Notion had cut all data flows to the vendor [2]. On 4 November, Fireworks erased everything Notion had stored there [2]. Then the incident widened. Fireworks flagged possible customer-data access on 6 November and confirmed it on 8 November [3]. By 11 and 12 November, Notion had revoked its own exposed keys, and returned the third-party keys found in users' messages to the vendors that issued them [4].

The mechanism underneath is one chain with four links. When you buy an AI feature, you buy its inference supply chain too. Your sensitive text transits a company your procurement team never vetted. The vendor pools the cost — one system serves many buyers — and the buyer absorbs the risk, because the blast radius lands on your keys, not theirs. That is why we argued earlier that 23 of 26 AI builds saved nothing: the math has to be done per dependency, not per category [5]. I keep coming back to how ordinary each link looks on its own — a vendor, a chat box, a key pasted in — and how the whole chain fails at once when one link breaks.

## By the numbers
- **$0.30 per million tokens:** Revolut's blended self-hosted cost, about one-tenth of its prior spend [1]
- **56 graphics processors:** the fleet serving the default model to roughly 2,000 engineers [1]
- **Under 1% of workspaces:** Notion's upper bound on workspaces possibly affected through Fireworks [3]

<!-- tactical-insight -->
## Where this bites
The teams closest to this are not choosing build or buy wholesale. They are choosing per dependency, and pricing who owns the failure. Revolut kept the frontier tools, but only on an exception list, after running them under strict budgets because engineers were spending $1,000 to $10,000 a month without proportional return [1]. Notion went the other way: it turned off its Insights feature and stopped sending data to Fireworks, then spent the following week pushing exposed keys back to their issuing vendors [4]. What I am watching next is whether disclosure pages start naming the full vendor chain up front. Notion's notice tells you which vendor was reached, but not who else sits inside that vendor's own stack [2]. The buyers who press that question — who runs your inference, and what happens to our data on your worst day — are pricing the answer into the subscription.

<!-- nuanced-takeaway -->
## The catch
Self-hosting is cheap only once you carry the scale that makes it cheap. Revolut's 56-chip fleet serves roughly 2,000 engineers, and its headline savings are the bank's own measurements, not an audit [1]. Not every buyer has that scale, and the flat bill can hide the platform-engineering salary line under it. One breach did not make every vendor a hazard, either. It made the vendor chain a question you can now price — and Revolut is an EU-regulated bank that answered it by owning the stack [1]. My reading, held loosely: the honest unit for 2026 is per-dependency ownership, and for each one you name whose pager fires. Buy only where you can accept that the failure will be someone else's procurement, and your keys.

## Related reading
<!-- internal-links -->

## Sources
- [1] Connor Jones, "British fintech Revolut slashes AI coding costs 10x by cutting out Claude and going self-hosted" — https://www.theregister.com/ai-and-ml/2026/11/03/revolut-glm-self-hosted/
- [2] Notion, "Notice about the Fireworks AI incident that may impact some Notion workspaces" — https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor
- [3] Relay, "Fireworks AI breach may have exposed some Notion AI chat transcripts, Notion says" — https://onthewire.ai/article/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts-notion-says
- [4] HackTrack, "Fireworks AI breach exposed some Notion AI chat transcripts" — https://hacktrack.io/blog/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts
- [5] Giniloh, "AI Build vs Buy: 23 of 26 Builds Saved Nothing" — https://aichieve.net/23-of-26-builds-saved-nothing/
