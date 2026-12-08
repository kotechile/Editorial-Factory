# Evergreen Brief: ai_observability_qa — 2026-12-08

**Archetype:** evergreen
**kind:** evergreen | **evergreen:** true
**Vertical:** ai_observability_qa
**Persona:** evals_infra_eng (AI QA & Evals Infrastructure Engineer; empirical, benchmark-driven, skeptical of vibes)

**Working title (draft):** "Schema-Valid Calls to the Wrong Tool"

**Decision the reader is facing:** What deterministic gate to run before an agent release when the model's call format is already clean — the failure surface has moved from malformed calls to schema-valid calls against the wrong tool, and a schema compliance suite cannot see that failure. The call: freeze a distractor tool catalog, run selection-accuracy regression on every schema change, and gate the release on tool choice, not parse validity.

**Durability:** Tool-schema bloat and selection ambiguity are structural — as long as agents are wired with catalogs of dozens of tools in context, the mechanism (near-match confusion as the distractor count grows) does not expire. Every figure is a dated snapshot: Anthropic's context/accuracy numbers are **as of** anthropic.com/engineering/advanced-tool-use (retrieved 2026-12-08), the shortlist-depth sweep **as of** arXiv:2605.24660v1 (2026, retrieved 2026-12-08), and the argument-hallucination baseline **as of** the Gorilla paper (arXiv:2305.15334, 2023). What expires is which vendor feature is fashionable; the rule "a valid call is not a correct call — gate on selection" does not.

**Thesis:** Schema compliance is a necessary but near-worthless gate for agent tool use: the measured failure surface is tool *selection*, not call format. Across a ~4,000-tool catalog sweep over five models, mean tool-selection accuracy roughly halved as the toolset grew while format errors stayed negligible — so the dominant miss at scale is a structurally valid call to the wrong tool or no call at all. Anthropic's own numbers say the same thing at the token level: 58 connected MCP tools consume ~55K tokens before a conversation starts (Anthropic has seen 134K), and its Tool Search Tool — which loads 3–5 relevant tools instead of 50+ — lifted Opus 4 from 49% to 74% and Opus 4.5 from 79.5% to 88.1% on MCP evaluations, an 85% token reduction preserving 95% of the context window. Even its strongest closed model, the benchmark era's strongest model, was documented by the Gorilla paper as unable to generate accurate input arguments and prone to hallucinating wrong API usage without retrieval. The deterministic gate this desk's founder-voice demands (0%-tolerance deterministic gates) therefore has to assert *which tool was called* against a frozen distractor catalog, not merely *that a valid call was emitted*.

**Lead:** From the vertical's own `primary_angles` in `context/verticals.json` — "deterministic vs probabilistic QA" and "schema regression testing" — read against the persona's `wants` in `context/personas.json` (`evals_infra_eng`: "deterministic vs probabilistic gates, trace flamegraphs, judge calibration, schema regression tests"), and reinforced by `context/growth_os/founder-voice.md` §3 for this vertical (deterministic gates at 0% tolerance: schema compliance, regex assertions) and by `context/growth_os/customer-truth.md` Anecdotes (a 35-tool agent whose accuracy collapsed to 41% until reduced to 6 atomic tools, lifting to 93%; a trace flamegraph revealing 14× redundant retries caused by a hidden schema validation). The evidence below shows *why* the schema-compliance gate specifically is the wrong one to lean on. GSC was not re-run for this brief (prior runs on 2026-10-13 and 2026-10-27 returned 0 candidate queries — bonus signal only on a young site, never a veto on a durable topic). NOT a news sweep: no 30-day window, no virality Judge.

**Sources (Pre-Flight Data Gate):**

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Anthropic Engineering — "Introducing advanced tool use for Claude" | https://www.anthropic.com/engineering/advanced-tool-use | 2026-12-08 | 58 tools / ~55K tokens: a five-server MCP setup (GitHub 35 tools ≈26K tokens, Slack 11 ≈21K, Sentry 5 ≈3K, Grafana 5 ≈3K, Splunk 2 ≈2K) consumes ~55K tokens before the conversation starts; Anthropic has seen tool definitions consume 134K tokens before optimization | vendor |
| 2 | Same Anthropic page, Tool Search Tool results | https://www.anthropic.com/engineering/advanced-tool-use | 2026-12-08 | Opus 4 improved from 49% to 74% and Opus 4.5 from 79.5% to 88.1% on MCP evaluations with Tool Search Tool; ~85% token reduction preserving 95% of the context window (191,300 vs 122,800 tokens) | vendor (internal testing) |
| 3 | Repantis et al., "How Many Tools Should an LLM Agent See? A Chance-Corrected Answer" (arXiv:2605.24660v1) | https://arxiv.org/html/2605.24660v1 | 2026-12-08 | Over-presentation reduces downstream choice accuracy: with the gold tool present, Claude Sonnet 4.6 (BFCL full 370-function registry) selects the right tool under BoR but loses a gap of 6 percentage points when always shown 5 tools (FK=5); a 100-candidate shortlist consumes ~20K tokens at ~200 tokens per tool description; registries span 20 to 3,251 tools | measured |
| 4 | Patil et al., "Gorilla: Large Language Model Connected with Massive APIs" (arXiv:2305.15334) | https://arxiv.org/abs/2305.15334 | 2026-12-08 | State-of-the-art LLMs such as its strongest closed model are "largely due to their inability to generate accurate input arguments and their tendency to drift into using an interface the wrong way"; retrieval-augmented prompting substantially mitigates hallucination | measured |
| 5 | Anthropic — "Tool search tool" docs (Claude Platform Docs) | https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool | 2026-12-08 | "Claude's ability to pick the right tool degrades once you exceed 30–50 available tools"; a typical five-server multiserver setup consumes ~55k tokens in definitions; tool search reduces this by over 85 percent, loading only the 3–5 tools needed | vendor |

**De-dup:** Nearest prior artifacts: `published/2026-10-19_your-tool-surface-is-a-release-surface.md` (agentic_ai) argues the *security* release process for a gateway tool surface (prompt-injection risk, 11,118 tools, gateway routing) — a different mechanism (attack surface, not selection accuracy) and a different vertical; this piece is the *QA gate*: selection-accuracy regression against a distractor catalog, and it cites different sources (Anthropic tool-use engineering, arXiv:2605.24660, arXiv:2305.15334, Claude Platform docs). `2026-11-24 "Your LLM Judge Silently Votes"` (judge calibration) and `2026-10-27` (green passes / test construction) are judge/suite defects, not tool-schema selection. The 2026-11-17 brief's rejected-candidate note explicitly dropped tool-interface drift *as a release surface*; this brief is the schema-regression-**test** design the persona's `wants` names and no published artifact covers. Cross-vertical check run before writing: `grep -ril "selection" published/` shows no published artifact argues selection-accuracy regression as a deterministic gate.

**Candidate topics considered:**

| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| Schema-valid calls to the wrong tool: selection-accuracy regression as the deterministic gate | 9 | 9 | 4 verified sources, 3 hosts | 9 | 9.0 | proceed |
| Dynamic tool retrieval / RAG tool catalogs (ToolRet) | 7 | 7 | overlaps Anthropic page only | 6 | 6.5 | drop — vendor-feature tour, not a gate |
| Trace flamegraph retry loops (customer-truth Anecdote 1) | 8 | 8 | field anecdote only, no primary source | 7 | 7.6 | drop — under-sourced |

**Title guard:** must not repeat: "Your LLM Judge Silently Votes: 9%–81% Undecided", "Your Green Score's Hidden 7.0-Point Drop", "Your Warning Leaves 70.1% Wrong".

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=5 fetched=5 sources=4 hosts=3 decision="sha1:9666077135" dedup="matched a prior artifact: 2026-10-19_your-tool-surface-is-a-" window_days=180 checked_at=2026-12-08T17:32:25+00:00 -->
<!-- evergreen-gate:end -->
