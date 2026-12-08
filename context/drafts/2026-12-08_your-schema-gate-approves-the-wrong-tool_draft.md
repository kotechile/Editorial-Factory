---
title: Your Schema Gate Approves the Wrong Tool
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

One more number makes the stakes plain. Anthropic measured 58 connected tools eating about 55K tokens before a conversation starts, and has seen setups reach 134K [1]. GitHub alone was 35 tools ≈26K tokens; Slack, 11 tools ≈21K. A list that fat is not a convenience. It is a field of look-alike options in front of every choice the agent makes.

<!-- body -->
## Why the shape check reports green while picks degrade

A schema check is a parser's opinion. It asks one question: does this call fit the declared shape? Tool selection asks another: of all the look-alike tools on offer, was this the right one for the request at hand? The two questions share words and nothing else. That is why a tool list can double and the shape check never moves.

The picking side does move. The sweep covered five models and registries from 20 to 3,251 functions, with test catalogs scaled to about 4,000 tools. Its finding: showing the agent too much cost accuracy even when the right tool was present — a strong model gave up a 6-point gap when a shortlist of 5 tools sat beside the full registry [2]. And a shortlist of 100 tools burns about 20K tokens at ~200 tokens per description [2]. All of it spent on look-alikes before the talk begins.

This is not a new-model problem. The Gorilla paper found it years ago in the era's strongest closed model. Its misses came from weak input arguments and a pull to use an interface the wrong way, and showing it the right docs largely fixed it [3]. The wrong-tool miss has been the main one for years. The industry just built gates for the part that is easy to lint.

## What the field's own fix reveals

Vendors did not answer this by tightening schemas. Anthropic shipped a tool search that inverts the design. Instead of loading 50-plus tool definitions into context, the model searches the registry and loads only the 3 to 5 tools it needs. Its docs put the limit in one line: tool picking degrades once you pass 30 to 50 tools. The measured lift on its own agent tests was large — Opus 4 went from 49% to 74%, Opus 4.5 from 79.5% to 88.1% — with an ~85% cut in tokens that kept 95% of the context window [1][4]. A fix that works by showing the model fewer tools is a diagnosis in itself. The failure lives in picking under clutter, not in call shapes.

Field results say the same from the other side. A 35-tool agent fell to 41% accuracy until its owners cut it to 6 atomic tools — then it rose to 93%. No model swap. No prompt rewrite. The clutter was the bug.

## The gate to run instead

A zero-tolerance deterministic gate still belongs in the release, but it has to assert *which* tool was called, not just that *a* well-formed call came out. Three assertions cover it:

1. **Freeze the production tool list as a test fixture.** Picking accuracy only means something against a fixed list. A suite that tests 6 curated tools while production runs 58 is testing a different agent. Freeze the real list, look-alikes included, and version it with each release.
2. **Run selection regression on every schema change.** Each new tool, each edit to a description, changes the field of look-alikes — not just the tool it touches. The regression asserts the expected tool per intent case, and no call at all where the intent is not tool-shaped.
3. **Gate the release on picking, not parse validity.** Keep the schema suite; it is cheap and bad shapes still happen. But let a picking miss block the release, and let a clean shape run alone approve nothing.

The durable rule is short: a valid call is not a correct call. The shape check certifies half of the exchange; picking decides whether the other half is even about the right thing. One measured line holds across catalog sizes, models, and years — accuracy falls as look-alikes grow, format errors do not — so the gate that watches the falling line is the one that catches the release that would have shipped.

<!-- takeaways -->
**Takeaways:** Freeze the production tool list as a test fixture. Run picking regression on every schema and description change. Keep the shape check, but never let a clean parse approve a release — assert which tool was called.
