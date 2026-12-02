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
meta_title: "One-Tenth the Bill: Your Vendor's Breach, Your Keys"
meta_title_source: "derived_from_title"
meta_description: "On 3 November, two companies made opposite versions of the same bet. Revolut, the fintech, told a conference that its AI coding bill had fallen to about a…"
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/one-tenth-the-bill-vendor-breach-your-keys/featured.jpg"
image_style: "long_lens_industry"
image_model: "flux"
image_alt: "Self-Hosting Flips The AI Build-Buy Math. Owned GPU rack row beside a vendor-caged inference rack with cables fanning out to customer"
image_caption: "Self-Hosting Flips The AI Build-Buy Math: Revolut proved it's one-tenth the cost; Notion proved buying ships someone else's breach."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
On 3 November, two companies made opposite versions of the same bet. Revolut, the fintech, told a conference that its AI coding bill had fallen to about a tenth of what it paid Anthropic and OpenAI, by running an open-weight model — a model whose weights anyone can download — on chips it owns [1]. The same day, Notion, the workspace app, cut its systems off from Fireworks AI, an inference vendor whose breach had exposed its users' chat transcripts, along with the access keys typed into them [2]. Self-hosting is now the cheap option. Buying is the one that ships you someone else's incident. The build-versus-buy question has a new unit, because the two columns just swapped prices: whose pager fires at 3 a.m.

<!-- tldr -->
## At a glance
Engineering leaders weighing vendor AI platforms against self-hosted models now have pricing proof on both sides. A fresh breach shows what the "buy" column quietly carries: a vendor chain you never contracted, and the rotate-your-keys notice that follows it.

<!-- tension -->
## The cheap option flipped sides
The two events land within a day of each other, and they are one calculation running both ways. Revolut's AI operations lead, David Abitbol, described the build path at an industry talk in New York [1]. Revolut says it started with an open-weight model from Z.ai, a Chinese lab, then served a newer version of that model on 56 graphics processors to roughly 2,000 engineers [1]. The blended cost came to $0.30 per million tokens — a token being roughly a word fragment — or about a tenth of what the bank had paid for Codex and Claude Code [1]. "The frontier is the exception," Abitbol said of the pricey tools that remain [1].

Notion's notice shows the buy path's failure mode. The attacker never touched the company's own systems. They reached Fireworks, the vendor Notion had chosen to run its open-weight models for the Insights feature. Notion says fewer than 1% of workspaces may have had transcripts exposed [2].

The dates show why the risk is chained, not owned. Fireworks first told Notion on 2 November that a small dataset had been accessed; it turned out to be synthetic test data [3]. Notion cut all data flows the next morning, and on 4 November Fireworks erased everything Notion had stored there [2]. Then the incident widened. Fireworks flagged possible customer-data access on 6 November and confirmed it on 8 November [3]. By 11 November Notion had revoked its own exposed keys, and the next day it passed the third-party keys found in users' messages back to the vendors that issued them [4].

I read those two phases as one lesson, and the mechanism underneath is plain. When you buy an AI feature, you buy its supply chain too: your sensitive text transits a company your procurement team never vetted. That pools the vendor's cost, because one system serves many buyers. It scatters the buyer's risk, because the blast radius lands on your keys, not theirs. This is why our earlier count of 26 builds found that [23 of 26 AI builds saved nothing](/23-of-26-builds-saved-nothing/): the math has to be done per dependency, not per category [5].

## By the numbers
- **$0.30 per million tokens:** Revolut's blended cost for its self-hosted model, about a tenth of its prior spend [1].
- **56 graphics processors:** the fleet serving roughly 2,000 engineers, with frontier tools as the exception [1].
- **Under 1% of workspaces:** Notion's upper bound on those possibly affected through Fireworks [3].

<!-- tactical-insight -->
## Where this bites
The teams closest to this are not choosing build or buy wholesale. They are choosing per dependency, and pricing who owns the failure. Revolut kept the frontier tools, but only on an exception list, after running them under strict budgets because engineers were spending $1,000 to $10,000 a month without proportional return [1]. Notion went the other way after the breach: it turned off Insights, stopped serving open-weight models through Fireworks, and spent the following weeks pushing exposed keys back to their issuing vendors [4].

What I am watching next is whether disclosure pages start naming the full vendor chain up front. Notion's notice tells you which vendor was reached, but not who else sits inside that vendor's own stack [2]. The buyers who press that question — who runs your models, and what happens to our data on your worst day — are pricing the answer into the subscription.

<!-- nuanced-takeaway -->
## The catch
Self-hosting is cheap only once you carry the scale that makes it cheap. Revolut's 56-chip fleet serves roughly 2,000 engineers, and its headline speed gains are the bank's own measurements, not an audit [1]. Not every buyer has that scale, and the flat bill can hide the platform-engineering salary line under it. One breach did not make every vendor a hazard, either. It made the vendor chain a question you can now price — and Revolut is an EU-regulated bank that answered it by owning the stack [1]. My reading, held loosely: the honest unit for 2026 is per-dependency ownership. For each one, name whose pager fires. Buy only where you can accept that the failure will be someone else's procurement, and your keys.

## Related reading
<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Agentic AI Adoption Soars, But Profits Stall in 2026" -> /agentic-ai-adoption-soars-but-profits-stall-in-2026/ [same site (aichieve.net); same category; topical overlap: companies] Link "Agentic AI Adoption Soars, But Profits Stall in 2026" in the section where the article touches companies. -->
<!-- internal-link hint: "Cloud Support Costs" -> /your-support-bill-an-engineer-at-190k/ [same site (aichieve.net); same category; topical overlap: bill] Link "Cloud Support Costs" in the section where the article touches bill. -->
<!-- internal-link hint: "Egress Pricing: Six Times the Storage Line" -> /your-egress-bill-six-times-storage/ [same site (aichieve.net); same category; topical overlap: bill] Link "Egress Pricing: Six Times the Storage Line" in the section where the article touches bill. -->
## Related reading

- [Agentic AI Adoption Soars, But Profits Stall in 2026](/agentic-ai-adoption-soars-but-profits-stall-in-2026/)
- [Cloud Support Costs](/your-support-bill-an-engineer-at-190k/)
- [Egress Pricing: Six Times the Storage Line](/your-egress-bill-six-times-storage/)
<!-- internal-links:end -->

## Sources
- [1] Connor Jones, "British fintech Revolut slashes AI coding costs 10x by cutting out Claude and going self-hosted" — https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345
- [2] Notion, "Notice about the Fireworks AI incident that may impact some Notion workspaces" — https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor
- [3] Relay, "Fireworks AI breach may have exposed some Notion AI chat transcripts, Notion says" — https://onthewire.ai/article/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts-notion-says
- [4] HackTrack, "Fireworks AI breach exposed some Notion AI chat transcripts" — https://hacktrack.io/blog/fireworks-ai-breach-exposed-some-notion-ai-chat-transcripts
- [5] Giniloh, "AI Build vs Buy: 23 of 26 Builds Saved Nothing" — https://aichieve.net/23-of-26-builds-saved-nothing/
