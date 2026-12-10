---
title: "Your Agent Picks Wrong: 85% to 45% as Tools Grow"
vertical: agentic_ai
meta_title: "Your Agent Picks Wrong: 85% to 45% as Tools Grow"
meta_description: Benchmarks show tool selection falling from 85% at 5 tools to 45% at 20. Fetch-on-demand mounting triples accuracy and halves prompt tokens.
primary_keyword: tool registry
secondary_keywords: [agent tool selection, RAG-MCP, MCP tool design]
kind: evergreen
archetype: evergreen
true: true
persona: ai_architect
one_big_thing: "Selection accuracy collapses as the tool list grows, and fetch-on-demand mounting triples it while cutting prompt tokens by half. The fix is registry design, not a bigger model."
date: 2026-12-10
slug: agent-tool-registry-accuracy
image:
image_alt: "Tool Registry Design Decides Agent Accuracy. Card-catalog registry in cut paper: dozens of index cards spill across the left, three fetched"
image_path: "context/assets/illustrations/agent-tool-registry-accuracy/featured.jpg"
image_style: "paper_collage"
image_model: "nanobanana"
image_caption: "Tool Registry Design Decides Agent Accuracy: Tool selection falls from 85% to 45% as registries grow — on-demand mounting triples."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
When your agent picks the wrong tool, the registry decides the outcome, not the model. One study tracked what happens as the list grows: selection held near 85% with only five tools on it, then slid to 45% at twenty [2]. A registry that loads tools only on demand stayed above 80% even at fifty [2]. The design call, in other words, is not which model to buy. It is what the model is ever asked to choose between.

<!-- tldr -->
## At a glance
This article is for teams building agents that call tools. Three published studies agree that selection accuracy falls as the tool list grows, and that loading tools on demand rebuilds it. The accuracy budget is spent where the tools are defined.

<!-- tension -->
## Why the registry sets the ceiling

I read the three studies side by side before trusting the pattern, because it is unusually steady. A May 2025 study of function calling grew the tool section of the prompt from 8,000 to 120,000 tokens. Hit rates fell between 7% and 85%, depending on the model and the data [1]. The damage came from two habits: malformed calls, and arguments the model invented [1]. A second study traced the same curve at small scale — 85% correct at five tools, 45% at twenty [2]. A 2026 study closed the loop: every model it tested lost ground once the candidate list passed ten, and a fetch-style fix won back up to 25% on average [4].

The mechanism is plain once stated. The model must read every tool description in its window and pick among them, so each added tool multiplies the ways to get it wrong — and the window is a budget of its own, which is why memory tiering exists: see [Agent Memory Management](/your-memory-tier-is-solved-29-of-199/). Anthropic's engineering guidance says too many tools with fuzzy, overlapping jobs pull an agent off the efficient path [5]. That hurts teams that answer every new capability by loading one more tool. It rewards teams that treat the list as a lookup problem: fetch the few tools the task plausibly needs, keep the rest unmounted.

## By the numbers
- **Five tools:** where plain selection still lands near its ceiling — 85% [2]
- **Fifty tools:** where on-demand loading still holds above 80%
- **206 to 72:** the token cost of one tool reply, verbose form against Anthropic's trimmed one

<!-- tactical-insight -->
## Where teams are moving

The teams closest to this problem are not swapping models. My reading, held loosely, is that they are restructuring what the model chooses among. RAG-MCP — Retrieval-Augmented Generation (RAG), a small search step that fetches the few tool definitions that matter before the model sees the rest — more than triples how often the right tool gets picked: 43% against a 14% baseline [3]. It also cuts prompt tokens by more than half [3]. The standard underneath is the Model Context Protocol (MCP), which links agents to tools. An MCP server can hold hundreds of tools while the model sees only a handful.

The definitions follow the same rule. Give each tool one distinct job, and namespace it so the agent can tell close cousins apart [5]. Keep responses thin — Anthropic's worked example trims a tool reply from 206 tokens to 72 [6]. In the field, one team cut a bloated 35-tool registry to 6 atomic tools with strict schemas, and correct picks rose from 41% to 93% [customer-truth field anecdote, not a paper figure].

One caution from the same 2026 evidence: even a rule-based chooser degrades as the list grows, so the lookup index needs the same one-job discipline as the tools it filters [4]. The question next is whether on-demand loading holds up at production list sizes. The signal that answers it is a registry test on your own workload, not another leaderboard.

<!-- nuanced-takeaway -->
## The catch

The headline numbers come from different settings and cannot be chained into one story. The small-list curve is plain selection across list sizes [2]. The benchmark pair is one dataset under the fetch fix [3]. The wide band spans model and data conditions, so cite the whole range, never one endpoint [1]. And the fetch step is itself a chooser, which means it inherits the same failure mode it was built to fix [4]. What I take from this is not that registries are solved, but that the accuracy budget is spent where the tools are defined — and a team that never audits its registry leaves that budget on the table.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "Agent Memory Management" -> /your-memory-tier-is-solved-29-of-199/ [same site (aichieve.net); same category; topical overlap: agent, model, registry, tool] Link "Agent Memory Management" in the section where the article touches agent, model, registry. -->
<!-- internal-link hint: "91% Precision, 66 Days Late" -> /agent-detector-precision-66-days/ [same site (aichieve.net); same category; topical overlap: agent, agents, wrong] Link "91% Precision, 66 Days Late" in the section where the article touches agent, agents, wrong. -->
<!-- internal-link hint: "Agent Identity: The Wrong Layer" -> /agent-identity-missed-the-real-breach/ [same site (aichieve.net); same category; topical overlap: agent, agents, wrong] Link "Agent Identity: The Wrong Layer" in the section where the article touches agent, agents, wrong. -->
## Related reading

- [Agent Memory Management](/your-memory-tier-is-solved-29-of-199/) — more on Autonomous & Agentic Workflows
- [91% Precision, 66 Days Late](/agent-detector-precision-66-days/) — more on Autonomous & Agentic Workflows
- [Agent Identity: The Wrong Layer](/agent-identity-missed-the-real-breach/) — more on Autonomous & Agentic Workflows
<!-- internal-links:end -->

## Sources
- [1] arXiv, LongFuncEval — https://arxiv.org/html/2505.10570
- [2] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [3] arXiv, RAG-MCP — https://arxiv.org/html/2505.03275
- [4] ar5iv, Try, Check and Retry — https://ar5iv.labs.arxiv.org/html/2603.11495
- [5] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
- [6] Anthropic engineering blog (mirror), Writing effective tools for agents — https://raw.githubusercontent.com/RobGruhl/anthropic-docs-mirror/main/engineering-blog/writing-tools-for-agents.md
