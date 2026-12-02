# Angle Brief: enterprise_build_vs_buy — 2026-12-02

**Headline (working):** The Vendor Breach You Didn't Sign For: Self-Hosting Is Now the Cheap Option
**Angle Type:** Synthesis
**Synthesis anchors:** #1 Revolut makes self-hosted GLM the default coding model (https://www.theregister.com/ai-and-ml/2026/11/03/british-fintech-revolut-slashes-ai-coding-costs-10x-by-cutting-out-claude-and-going-self-hosted/5307345, 2026-11-03) ⨂ #2 Notion's Fireworks AI third-party vendor disclosure (https://www.notion.com/help/security-incident-involving-a-third-party-ai-vendor, observed 2026-12-02; events 2026-11-03/04)

**Judge scoring (§2.5):**
- Seed result: `rows=3 candidates=2` (heuristic 0.79 on this pair). Judge scores the seeded pair.
- Emergence (0.35): 9.0 — Revolut proves the build side is now priced and flat: 56 B200 GPUs serve GLM-5.3 to ~2,000 engineers at $0.30 per million tokens, "about a tenth" of what the company spent on Codex and Claude Code, with "the frontier is the exception." Notion proves the buy side's new failure mode: a disclosure page telling customers that their AI chat transcripts — including API tokens typed into chat — were exposed through Fireworks, an inference vendor Notion chose, and that Notion disconnected on 2026-11-03 and Fireworks deleted data on 2026-11-04. Neither source states the resulting thesis: buying software used to delegate the risk; it now chains it. Every SaaS AI feature is a stack of sub-vendors the buyer never signed, and the buyer is the one sending out the rotate-your-credentials notice.
- Dual Authority (0.30): 8.5 — both legs primary and dated in-window: The Register's report of Abitbol's AI Engineer NYC talk (verified against the article's own text on 2026-12-02: "60 percent improvement in coding time and a 70 percent improvement in lead time", "56 Nvidia B200 GPUs", "$0.30 per million input/output tokens", "the frontier is the exception"), and Notion's own first-party incident page (verified on 2026-12-02: disconnect 2026-11-03, deletion 2026-11-04, "the full text of the user's chat messages... including any names, email addresses, API tokens").
- Tension & Shareability (0.35): 9.0 — forces the eng-leader reader to re-ask the build-vs-buy question per dependency, not per category, and to grade vendors on their sub-vendor chains. Revolut's counter-figure ("our invoice is one-tenth") vs. Notion's customer workloads (rotate API keys tonight) is a hard P&L-versus-risk choice.
- **Synthesis Composite: round(0.35·9.0 + 0.30·8.5 + 0.35·9.0, 1) = 8.9 ≥ 8.0** — proceeds (precedence: best single-signal candidate scored ~7.8 on #1 alone; margin ≥ 0.3).

**Thesis:** The build-vs-buy ledger has grown a third column: who owns the failure. Self-hosting is no longer the expensive control-freak option — Revolut runs it for a tenth of the bill and calls the frontier model the exception. Buying is no longer the safe delegation — Notion's customers are rotating credentials because an inference vendor they never contracted leaked their chat transcripts. The right question in 2026 is not "build or buy?" but "for this dependency, whose 3 a.m. is it?" — and every AI feature a team buys without asking it inherits an outage, a breach, or a rotate-everything notice authored by someone else's procurement.

**Corroboration row:** #3 Dmitry Kudryavtsev's self-hosted agentic software factory (https://kudmitry.com/articles/self-hosted-software-development-factory/, 2026-11-29, 331 HN points) — the same who-owns-the-failure calculation made by a single engineer, replacing cloud dev-tool subscriptions with owned hardware and a home GPU box behind a VPN.

**Runner-ups (answered):** Pair #2 ⨂ #3 (vendor chain vs. solo self-hosting) seeded at 0.77 — scored lower because the solo-engineer leg is anecdotal against the enterprise legs; kept as corroboration. Background (out of window, recorded as inputs): McKinsey State of AI 2026's 32% purchase-skip figure and the hissingkitty October build-vs-buy edition (host timed out twice on 2026-12-02; treated as unfetchable background).

**Persona:** eng_leader, decision: grade each dependency on who bears the failure — vendor-owned failure (buy, with sub-vendor audit) vs. owned hardware and weights (build, with the flat bill Revolut shows).

**Freshness:** all anchors dated 2026-11-03 → 2026-12-02, inside window 2026-11-02 → 2026-12-02.
