---
title: "Schema-Valid Calls to the Wrong Tool"
vertical: ai_observability_qa
kind: evergreen
archetype: evergreen
evergreen: true
persona: evals_infra_eng
one_big_thing: "Your agent's call format is already clean, because the failure moved: the measured miss at scale is a well-formed call against the wrong tool, and a schema check cannot see it. Gate on tool selection against a frozen distractor catalog, not on parse validity."
date: 2026-12-01
slug: schema-valid-calls-to-the-wrong-tool
synthesis: false
---

<!-- lead -->
Anthropic has watched tool definitions eat 134,000 tokens of an agent's context, with five linked MCP servers — Model Context Protocol servers, the standard way agents find tools — adding 58 tools and about 55,000 tokens before the conversation starts [1]. The vendor's fix is to search for the few relevant tools instead of loading all of them. On its own evaluations that change lifted Claude Opus 4's tool choice from 49% to 74% [1]. Nothing about the model's JSON output changed; only the number of similar tools sitting in front of it did.

<!-- tldr -->
## At a glance
Your schema gate passes while the agent calls the wrong tool. The measured miss at scale is a well-formed call against the wrong tool, not a broken one. Anthropic's docs put the cliff past 30–50 tools [4]. The gate that catches this is a selection test against a frozen distractor catalog.

<!-- tension -->
## The miss your tests cannot see
The schema-compliance suite earns its keep on malformed calls, and at scale that work is nearly over. The chance-corrected depth study measures the split directly: format errors are rare, and the miss concentrates in tool choice [2]. A 2023 baseline says the same thing in stronger words — even GPT-4, the strongest model of its benchmark era, showed a tendency to hallucinate the wrong use of an API call [3]. That is an Application Programming Interface call, a request your agent makes to outside software, and it parsed fine; it just asked the wrong endpoint. The failure moved, and most QA — quality assurance — suites stayed pointed at the old one.

The mechanism is arithmetic, not model weakness. Every tool description in context competes for the same choice, and the near-matches are engineered enemies: `notification-send-user` versus `notification-send-channel` is Anthropic's own example [1]. Token pressure makes it worse. At roughly 200 tokens per description, a shortlist of 100 candidates spends about 20,000 tokens before the query is processed [2]. A catalog that outgrows the context window collapses accuracy to zero, which the study authors call the context cliff [2]. Anthropic's cutoff of 30–50 tools is the vendor's own version of that boundary [4].

The remedy that works is subtraction, not description quality. Loading a few relevant tools on demand cut Anthropic's measured token bill by over 85% [4]. The depth study's adaptive policy matched the coverage of showing 50 tools while presenting only 7 on average [2]. Fewer distractors beat better prose. What I find hard to square is that teams keep tightening the one gate this evidence says is already passing.

## By the numbers
- **134,000 tokens:** What Anthropic reports consuming in tool definitions alone, before optimization [1].
- **3,251 tools:** The largest registry in the depth study, where a fixed 5-tool shortlist found nothing on hard queries [2].
- **Over 85%:** The typical cut in definition tokens from loading a few relevant tools on demand [4].

<!-- tactical-insight -->
## Test the choice, not the call
I keep coming back to how the teams closest to this failure test: they treat tool choice as a versioned interface, and their tests look like snapshot regression. Freeze a distractor catalog — the tools that will sit beside the real one in production, near-matches included — and assert on every schema change which tool the model calls. That is a regression test: a fixed set of tasks run again on every change, with any drift treated as a defect. Anthropic's own guidance runs the check when a catalog grows, not when a model changes, because selection degrades past 30–50 tools [4]. This is the deterministic half of the pipeline this desk has argued for before — [70% of agent failures left the tests green](/agent-failures-tests-stayed-green/) — and tool selection is exactly the kind of failure those green tests sit next to. The one number to watch is the diff between catalogs. If a new tool version moves selection accuracy on unchanged tasks, that diff is your regression, and it arrives with the schema change rather than with a model upgrade.

<!-- nuanced-takeaway -->
## The catch
The catch is that Anthropic's accuracy numbers are internal vendor testing, and the depth study covers retrieval, not your catalog [1][2]. What the evidence establishes is the direction and the mechanism: showing the model more tools costs accuracy, and the cost lands on tool choice rather than on format [2]. What I keep coming back to is the cheapest honest version of the gate — a fixed task set, a frozen distractor list, and one assertion that the right tool was called. If your release suite cannot answer "which tool did it call", it is not testing the failure that dominates. A valid call to the wrong tool is still the wrong tool.

## Related reading

<!-- internal-links -->

## Sources
- [1] Anthropic Engineering, "Introducing advanced tool use for Claude" (retrieved Dec. 1, 2026) — https://www.anthropic.com/engineering/advanced-tool-use
- [2] Repantis et al., "How Many Tools Should an LLM Agent See? A Chance-Corrected Answer", arXiv:2605.24660v1 (retrieved Dec. 1, 2026) — https://arxiv.org/html/2605.24660v1
- [3] Patil et al., "Gorilla: Large Language Model Connected with Massive APIs", arXiv:2305.15334 (retrieved Dec. 1, 2026) — https://arxiv.org/abs/2305.15334
- [4] Anthropic, "Tool search tool", Claude Platform Docs (retrieved Dec. 1, 2026) — https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
