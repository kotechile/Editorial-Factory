<!-- review-note -->
THROUGH-LINE: A schema-compliance gate passes the release that ships a well-formed call to the wrong tool, because the measured failure surface at catalog scale is tool *selection*, not call format — so the deterministic gate must assert which tool was called against a frozen distractor list.

SHAPE: lead — the wrong-tool miss stated with the sweep's halving and Anthropic's token bill as stakes ; At a glance — one plain paragraph naming subject, reader, finding ; The big picture — the evidence chronology (Gorilla 2023 baseline → 2026 sweep → Anthropic's 2026 numbers), stated once, then why the two checks diverge ; What I'd watch — the tactical section: what the vendors and teams closest to this are doing (tool search, atomic-tool cuts) and what answers the open question next ; The catch — the schema suite still earns its place; the risk is testing a curated list instead of the real one.

NOT YET EARNED: the draft's "field results" 35-tool anecdote arrives without a citation tag — keep it but attribute it to the desk's customer-truth record plainly. The "6-point gap" needs its base stated (right tool present, full registry beside a 5-tool shortlist). The lead's "weeks later" anecdote is illustrative, not reported — mark it as the pattern, not a case. Nothing else overreaches the brief.

<!-- lead -->
Here is a release gate that keeps passing releases it should stop. A team ships a new tool schema, runs its compliance suite, sees zero format errors, and signs off. Later the agent calls `create_ticket` after someone asked it to close one — a well-formed call on the first try, aimed at the wrong tool. The measured reason sits in a sweep of tool lists up to roughly 4,000 items across five models: as the list grows, mean picking accuracy falls to about half while format errors stay near zero [2]. The failure surface moved from bad shapes to good shapes aimed at the wrong tool, and the schema gate was built for the old one.

One more number makes the stakes plain. Anthropic measured 58 connected tools eating about 55K tokens before a conversation starts, and has seen setups reach 134K [1]. GitHub alone was 35 tools ≈26K tokens; Slack, 11 tools ≈21K. A list that fat is not a convenience. It is a field of look-alike options in front of every choice the agent makes.

<!-- tldr -->
## At a glance
This article is for engineers who gate agent releases on schema compliance. It argues that the measured failure at catalog scale is tool selection, not call format, and that the release gate must assert which tool was called, not just that a valid call came out.

<!-- body -->
## The big picture:

The evidence for this arrived in three waves, and the dates matter less than the direction. The Gorilla paper set the baseline in 2023: even the benchmark era's strongest closed model could not reliably generate accurate input arguments and drifted into using an interface the wrong way, and retrieval largely fixed it [3]. The 2026 sweep made the mechanism precise. It covered five models and registries from 20 to 3,251 functions, with test catalogs scaled to about 4,000 tools, and found that showing the agent too much cost accuracy even when the right tool was present [2]. A strong model gave up a 6-point gap when a shortlist of 5 tools sat beside the full registry. Anthropic's own engineering write-up, published the same season, said the same thing at the token level [1].

A schema check is a parser's opinion. It asks one question: does this call fit the declared shape? Tool selection asks another: of all the look-alike tools on offer, was this the right one for the request? The two questions share words and nothing else. That is why a tool list can double and the shape check never moves.

The picking side does move. A shortlist of 100 tools burns about 20K tokens at ~200 tokens per description, all of it spent on look-alikes before the talk begins [2]. I read that figure twice before the shape of the problem landed: every token of description is a chance for the model to pick a neighbour. The industry spent years building gates for the part that is easy to lint, while the part that fails at scale went unwatched.

## By the numbers

- Tool-selection accuracy fell to roughly half as catalogs scaled toward 4,000 tools, with format errors near zero [2].
- Anthropic measured 58 connected tools consuming about 55K tokens before a conversation starts [1].
- Anthropic's Tool Search Tool cut tokens about 85% while keeping 95% of the context window [1].

## What I'd watch:

The people closest to this are not tightening schemas — they are shrinking the menu. Anthropic shipped a tool search that inverts the design: instead of loading 50-plus tool definitions into context, the model searches the registry and loads only the 3 to 5 tools it needs. Its docs put the limit in one line: tool picking degrades once you pass 30 to 50 tools. The measured lift on its own agent tests was large — Opus 4 went from 49% to 74%, Opus 4.5 from 79.5% to 88.1% — with an ~85% cut in tokens that kept 95% of the context window [1][4]. A fix that works by showing the model fewer tools is a diagnosis in itself. The failure lives in picking under clutter, not in call shapes.

The desk's own customer-truth record carries the same finding from the other side. A 35-tool agent fell to 41% accuracy until its owners cut it to 6 atomic tools — then it rose to 93%. No model swap. No prompt rewrite. The clutter was the bug.

What answers the open question next is a gate that matches this evidence. A zero-tolerance deterministic gate still belongs in the release, but it has to assert *which* tool was called, not just that *a* well-formed call came out. Three assertions cover it. First, freeze the production tool list as a test fixture — a suite that tests 6 curated tools while production runs 58 is testing a different agent, so freeze the real list, look-alikes included, and version it with each release. Second, run selection regression on every schema change, because each new tool or edited description changes the field of look-alikes for every intent case, not just the tool it touches. Third, gate the release on picking, not parse validity: keep the schema suite, it is cheap and bad shapes still happen, but let a picking miss block the release. My reading, held loosely: the teams that freeze the distractor catalog first will be the ones whose regression numbers mean anything at all.

## The catch

The schema suite is not worthless — it is necessary and cheap, and malformed calls still happen. The trap is subtler. A selection gate only measures what its fixture contains, so a team that freezes a tidy 6-tool list while production runs a 58-tool MCP stack earns a green badge from a test of a different agent. MCP (Model Context Protocol) is the plug standard that wires those outside tool servers into the model's context, and its whole design pattern — connect everything, then prune — is what grows the look-alike field in the first place.

The durable rule is short: a valid call is not a correct call. The shape check certifies half of the exchange; picking decides whether the other half is even about the right thing. One measured line holds across catalog sizes, models, and years — accuracy falls as look-alikes grow, format errors do not. What I am watching next is whether teams version their frozen tool list with the same discipline they version their schemas, because that fixture is now the release gate, and a stale one approves everything.

<!-- takeaways -->
**Takeaways:** Freeze the production tool list as a test fixture. Run picking regression on every schema and description change. Keep the shape check, but never let a clean parse approve a release — assert which tool was called.

## Sources
- [1] Anthropic Engineering — "Introducing advanced tool use for Claude" — https://www.anthropic.com/engineering/advanced-tool-use
- [2] Repantis et al., "How Many Tools Should an LLM Agent See? A Chance-Corrected Answer" (arXiv:2605.24660v1) — https://arxiv.org/html/2605.24660v1
- [3] Patil et al., "Gorilla: Large Language Model Connected with Massive APIs" (arXiv:2305.15334) — https://arxiv.org/abs/2305.15334
- [4] Anthropic — "Tool search tool" docs (Claude Platform Docs) — https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool
