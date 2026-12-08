---
title: "Tool Selection: Your Schema Gate Approves the Wrong Tool"
vertical: ai_observability_qa
meta_title: Your Schema Gate Approves the Wrong Tool
meta_description: Tool-selection accuracy roughly halved across a ~4,000-tool catalog sweep while format errors stayed negligible — the agent's schema gate is guarding a door that no longer fails.
primary_keyword: tool selection
secondary_keywords: [agent evals, schema regression testing, tool retrieval, deterministic QA gates]
kind: evergreen
archetype: evergreen
evergreen: true
persona: evals_infra_eng
one_big_thing: "Across a ~4,000-tool catalog sweep over five models, tool-selection accuracy roughly halved as the toolset grew while format errors stayed negligible — the schema gate passes the release that ships a valid call to the wrong tool."
date: 2026-12-08
slug: your-schema-gate-approves-the-wrong-tool
sources:
  - https://www.anthropic.com/engineering/advanced-tool-use
  - https://arxiv.org/html/2605.24660v1
  - https://arxiv.org/abs/2305.15334
  - https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
---

<!-- lead -->
Here is a release gate that keeps passing releases it should stop. A team ships a new tool schema, runs its compliance suite, sees zero format errors, and signs off. Weeks later the agent is quietly calling `create_ticket` after someone asked it to close one — a well-formed call on the first try, against the wrong tool. The measured reason sits in a sweep of tool lists up to roughly 4,000 items across five models: as the list grows, mean picking accuracy falls to about half while format errors stay near zero [2]. The failure surface moved from bad shapes to good shapes aimed at the wrong tool, and the schema gate was built for the old one.

One more number makes the stakes plain. Anthropic measured 58 connected tools eating about 55K tokens before a conversation starts [1]. GitHub alone was 35 tools ≈26K tokens; Slack, 11 tools ≈21K [1]. A list that fat is not a convenience. It is a field of look-alike options in front of every choice the agent makes.

<!-- tldr -->
## At a glance
This article is for engineers who gate agent releases on schema compliance. It argues that the dominant failure is a valid call to the wrong tool, and that the gate must assert tool choice, not parse validity.

<!-- tension -->
## The big picture:

The evidence for this arrived in a fixed order, and it is worth stating once. The Gorilla paper found the failure in 2023, in the benchmark era's strongest closed model [3]. A 2026 catalog sweep measured how the failure scales [2]. Anthropic's own engineering page, retrieved December 2026, put vendor numbers on both the cost and the fix [1]. Nothing in that chain is new-model noise; the mechanism has held across three years of models.

What a schema check can see is narrow. It asks one question: does this call fit the declared shape? Tool selection asks another: of all the look-alike tools on offer, was this the right one for the request? The two questions share words and nothing else. That is why a tool list can double and the shape check never moves.

The picking side does move. The sweep covered five models and registries from 20 to 3,251 functions, with test catalogs scaled to about 4,000 tools [2]. Its finding: showing the agent too much cost accuracy even when the right tool was present — a strong model gave up a 6-point gap when a shortlist of 5 tools sat beside the full 370-function registry [2]. And a shortlist of 100 tools burns about 20K tokens at ~200 tokens per description [2]. All of it spent on look-alikes before the talk begins. I read that twice before accepting the direction of it: the gold tool was in front of the model the whole time, and extra options still pulled picks away from it.

The Gorilla result is the oldest and sharpest. The paper found the era's strongest closed model largely unable to generate accurate input arguments and prone to using an interface the wrong way, and showing it the right docs largely fixed it [3]. The wrong-tool miss has been the main one for years. The industry just built gates for the part that is easy to lint.

## By the numbers

- Anthropic has seen tool definitions consume 134K tokens before optimization [1].
- Tool picking degrades once you exceed 30 to 50 available tools, per Anthropic's own docs [4].
- A 35-tool agent fell to 41% accuracy; cut to 6 atomic tools, it rose to 93%.

<!-- tactical-insight -->
## What I'd watch:

The people closest to this failure did not answer it by tightening schemas. Anthropic shipped a tool search that inverts the design: instead of loading 50-plus tool definitions into context, the model searches the registry and loads only the 3 to 5 tools it needs [1]. Its docs put the limit in one line — picking degrades past 30 to 50 tools [4]. The measured lift on its own agent tests was large: Opus 4 went from 49% to 74%, and Opus 4.5 from 79.5% to 88.1%, with an ~85% cut in tokens that kept 95% of the context window [1].

A fix that works by showing the model fewer tools is a diagnosis in itself. The failure lives in picking under clutter, not in call shapes. Field results say the same from the other side: that 35-tool agent recovered to 93% with no model swap and no prompt rewrite — the clutter was the bug. What I am watching next is whether the sweep authors' chance-corrected metric gets adopted into standard agent eval suites, because that is what would turn this from vendor guidance into a regression gate with a number on it. The one live check I keep beside it is [what today's green score misses in real traffic](/your-agent-passes-the-test-but-428-rewrote-the-brief/) — a release gate needs both.

<!-- nuanced-takeaway -->
## The catch

A zero-tolerance deterministic gate still belongs in the release, but it has to assert *which* tool was called, not just that *a* well-formed call came out. Three assertions cover it.

First, freeze the production tool list as a test fixture. Picking accuracy only means something against a fixed list, so a suite that tests 6 curated tools while production runs 58 is testing a different agent. Freeze the real list, look-alikes included, and version it with each release. Second, run selection regression on every schema change. Each new tool, each edit to a description, changes the field of look-alikes for every intent case, not just the tool it touches. The regression asserts the expected tool per intent, and no call at all where the intent is not tool-shaped. Third, gate the release on picking, not parse validity. Keep the schema suite — it is cheap, and bad shapes still happen — but a picking miss blocks the release, and a clean parse alone approves nothing.

My reading, held loosely, is that the second assertion is where teams will slip: description edits feel like documentation, and they are the one change that silently redraws the look-alike field. The durable rule is short either way. A valid call is not a correct call, and across catalog sizes, models, and years one measured line holds — accuracy falls as look-alikes grow, format errors do not. The gate that watches the falling line is the one that catches the release that would have shipped.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Your Judge's 80% Overpays 39 Points" -> /your-judges-80-overpays-39-points/ [same site (aichieve.net); same category; topical overlap: gate, release, tool] Link "Your Judge's 80% Overpays 39 Points" in the section where the article touches gate, release, tool. -->
<!-- internal-link hint: "Right Locally, Wrong by 3.8 GW" -> /rack-ride-through-two-second-duty/ [same site (aichieve.net); same category; topical overlap: tool, wrong] Link "Right Locally, Wrong by 3.8 GW" in the section where the article touches tool, wrong. -->
<!-- internal-link hint: "Your 180-day model is already wrong" -> /your-180-day-model-is-already-wrong/ [same site (aichieve.net); same category; topical overlap: tool, wrong] Link "Your 180-day model is already wrong" in the section where the article touches tool, wrong. -->
## Related reading

- [Your Judge's 80% Overpays 39 Points](/your-judges-80-overpays-39-points/)
- [Right Locally, Wrong by 3.8 GW](/rack-ride-through-two-second-duty/)
- [Your 180-day model is already wrong](/your-180-day-model-is-already-wrong/)
<!-- internal-links:end -->

## Sources
- [1] Anthropic Engineering — "Introducing advanced tool use for Claude" — https://www.anthropic.com/engineering/advanced-tool-use
- [2] Repantis et al., "How Many Tools Should an LLM Agent See? A Chance-Corrected Answer" — https://arxiv.org/html/2605.24660v1
- [3] Patil et al., "Gorilla: Large Language Model Connected with Massive APIs" — https://arxiv.org/abs/2305.15334
- [4] Anthropic — "Tool search tool" (Claude Platform Docs) — https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
