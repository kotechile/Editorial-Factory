---
title: Your Tool Registry Decides If Agents Pick Right
vertical: agentic_ai
meta_title: Your Tool Registry Decides If Agents Pick Right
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
When your agent picks the wrong tool, the registry decides the outcome, not the model. One study tracked what happens as the list grows: selection held near 85% with only five tools on it, then slid to 45% at twenty [2]. A registry that loads tools only on demand stayed above 80% even at fifty [2]. The design call, in other words, is not which model to buy. It is what the model is ever asked to choose between.

<!-- tldr -->
## At a glance
This article concerns teams running agents that call tools. Published studies agree on the pattern: as the tool list grows, selection falls apart, and loading tools only on demand rebuilds it. The accuracy budget is spent where the tools are defined.

<!-- tension -->
## Why the registry sets the ceiling

What I find striking is how steady the pattern is across three studies. A May 2025 study of function calling grew the tool section of the prompt from 8,000 to 120,000 tokens. Hit rates fell between 7% and 85%, depending on the model and the data [1]. The damage came from two habits: malformed calls, and arguments the model made up out of thin air [1]. A second study traced the same curve at small scale — 85% correct at five tools, 45% at twenty [2]. A 2026 study closed the loop: every model it tested lost ground once the candidate list passed ten, and a fetch-style fix won back up to 25% on average [4].

The mechanism is plain once stated. The model must read every tool description in its window and pick among them, so each added tool multiplies the ways to get it wrong. Anthropic's engineering guidance says too many tools with fuzzy, overlapping jobs actively pull an agent off the efficient path [5]. That hurts teams that answer every new capability by loading one more tool. It rewards teams that treat the list as a lookup problem: fetch the few tools the task plausibly needs, keep the rest unmounted.

## By the numbers
- **Five tools:** where plain selection still lands near its ceiling — 85% [2]
- **Fifty tools:** where on-demand loading still holds above 80%
- **206 to 72:** the token cost of one tool reply, verbose form against Anthropic's trimmed one

<!-- tactical-insight -->
## Where teams are moving

Here is where the working teams land. They are not swapping models. They are restructuring what the model is asked to choose among. RAG-MCP — Retrieval-Augmented Generation (RAG) pointed at tool selection, meaning a small search step fetches the few tool definitions that matter before the model sees the rest — more than triples how often the right tool gets picked: 43% against a 14% baseline [3]. It also cuts prompt tokens by more than half [3]. The open standard underneath is the Model Context Protocol (MCP), which links agents to tools. An MCP server can hold hundreds of tools while the model sees only a handful.

The definitions themselves follow the same rule. Give each tool one distinct job, and namespace it so the agent can tell close cousins apart [5]. Keep responses thin — Anthropic's worked example trims a tool reply from 206 tokens to 72 [6]. In the field, one team cut a bloated 35-tool registry to 6 atomic tools with strict schemas, and correct picks rose from 41% to 93% [customer-truth field anecdote, not a paper figure].

One caution from the same 2026 evidence: even a rule-based chooser degrades as the list grows, so the lookup index needs the same one-job discipline as the tools it filters [4]. The question next is whether on-demand loading holds up at production list sizes. The signal that answers it is a registry test on your own workload, not another leaderboard.

<!-- nuanced-takeaway -->
## The catch

My own limit on all this: the headline numbers come from different settings, and I would never chain them into one story. The 85%-to-45% curve is plain selection across list sizes [2]. The 43%-versus-14% pair is one benchmark under the fetch fix [3]. The 7%-to-85% band spans model and data conditions, so cite the whole range [1]. And the fetch step is itself a chooser, so it needs the same one-job discipline as the tools it filters [4]. What I take from this is not that registries are solved, but that the accuracy budget is spent where the tools are defined — and a team that never audits its registry leaves that budget on the table.

## Sources
- [1] arXiv, LongFuncEval — https://arxiv.org/html/2505.10570
- [2] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [3] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [4] ar5iv, Try, Check and Retry — https://ar5iv.labs.arxiv.org/html/2603.11495
- [5] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
- [6] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
