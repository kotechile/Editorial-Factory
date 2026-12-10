---
title: Your Tool Registry, Not Your Model, Decides If the Agent Picks Right
vertical: agentic_ai
meta_title: Your Tool Registry, Not Your Model, Decides If the Agent Picks Right
meta_description: Benchmarks show tool selection falling from 85% at 5 tools to 45% at 20. Fetch-on-demand mounting triples accuracy and halves prompt tokens.
primary_keyword: tool registry
secondary_keywords: [agent tool selection, RAG-MCP, MCP tool design]
kind: evergreen
archetype: evergreen
evergreen: true
persona: ai_architect
one_big_thing: "Selection accuracy collapses as the tool list grows, and fetch-on-demand mounting triples it while cutting prompt tokens by half. The fix is registry design, not a bigger model."
date: 2026-12-10
slug: agent-tool-registry-accuracy
image:
image_alt:
---

<!-- lead -->
When your agent picks the wrong tool, the registry decides the outcome, not the model. One study tracked what happens as the list grows: selection held near 85% with only five tools on it, then slid to 45% at twenty [2]. A registry that loads tools only on demand stayed above 80% even at fifty [2]. The design call is therefore not which model to buy. It is what the model is ever asked to choose between.

<!-- tldr -->
## At a glance
This article is for teams whose agents call tools. Across three published studies, selection accuracy falls as the tool list grows, and loading tools on demand rebuilds it. The accuracy budget is spent where the tools are defined.

<!-- tension -->
## Why the registry sets the ceiling

The evidence arrives in a clear order, and the dates matter less than the agreement. In May 2025, a study of function calling grew the tool section of the prompt from 8,000 to 120,000 tokens, and hit rates fell between 7% and 85%, depending on the model and the data [1]. The damage came from two habits: malformed calls, and arguments the model invented [1]. A second May 2025 study traced the same curve at small scale — near the ceiling with five tools, roughly half that at twenty [2]. Then a 2026 study closed the loop: every model it tested lost ground once the candidate list passed ten, and a fetch-style fix won back up to 25% on average [4]. I read the three papers side by side expecting disagreement, and the curve repeats in every one of them.

The mechanism is not mysterious. The model must read every tool description in its window and pick among them, so each added tool multiplies the ways to misread the task and choose a near-cousin. It is like ordering from a fifty-page menu when the waiter could have brought the three dishes that fit your order — the long list itself is the hazard. Anthropic's engineering guidance says the same from practice: too many tools with fuzzy, overlapping jobs actively pull an agent off the efficient path [5]. That hurts teams that answer every new capability by loading one more tool. It rewards teams that treat the list as a lookup problem — fetch the few tools the task plausibly needs, keep the rest out of the window.

## By the numbers
- **Five tools:** where plain selection still lands near its ceiling — 85% [2]
- **Fifty tools:** where on-demand loading still holds above 80% [2]
- **206 to 72 tokens:** one tool reply, verbose form against Anthropic's trimmed one [6]

<!-- tactical-insight -->
## Where teams are moving

The teams closest to this problem are not swapping models. They are restructuring what the model is asked to choose among. The main move is RAG-MCP — Retrieval-Augmented Generation (RAG) pointed at tool selection, meaning a small search step fetches the few tool definitions that matter before the model sees the rest. It more than triples how often the right tool gets picked: 43% against a 14% baseline [3]. It also cuts prompt tokens by more than half, because the model reads only the fetched definitions instead of the whole catalog [3]. The standard underneath is the Model Context Protocol (MCP), the open protocol that links agents to tools; an MCP server can hold hundreds of tools while the model sees only a handful.

The definitions themselves follow the same rule. Give each tool one distinct job, and namespace it so the agent can tell close cousins apart [5]. Keep responses thin, too — Anthropic's worked example trims one tool reply from 206 tokens to 72 without losing what the agent needs [6]. In the field, one team cut a bloated 35-tool registry to 6 atomic tools with strict schemas, and correct picks rose from 41% to 93% — a customer-truth field anecdote, not a paper figure, but it points the same way as the benchmarks.

One caution travels with the fix. The 2026 study found that even a rule-based chooser degrades as its candidate list grows, so the retrieval index needs the same one-job discipline as the tools it filters [4]. What I am watching next is whether on-demand loading holds at production list sizes, and the signal that answers it is a registry test on your own workload — not another leaderboard.

<!-- nuanced-takeaway -->
## The catch

My limit on all this: the headline numbers come from different settings, and I would not chain them into one story. The collapse from the five-tool ceiling to the twenty-tool floor is plain selection across list sizes [2]. The 43%-versus-14% pair is one benchmark under the fetch fix [3]. The 7%-to-85% band spans model and data conditions, so cite the whole range, never one endpoint [1]. And the fetch step is itself a chooser, which means it inherits the very problem it solves if its own list grows sloppy [4]. What I take from this is not that registries are solved. It is that the accuracy budget is spent where the tools are defined — and a team that never audits its registry leaves that budget on the table.

## Sources
- [1] arXiv, LongFuncEval — https://arxiv.org/html/2505.10570
- [2] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [3] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [4] ar5iv, Try, Check and Retry — https://ar5iv.labs.arxiv.org/html/2603.11495
- [5] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
- [6] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
