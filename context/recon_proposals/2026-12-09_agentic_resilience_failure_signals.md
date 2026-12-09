# Signals: agentic_resilience_failure — 2026-12-09
**Window:** 2026-11-09 → 2026-12-09
**Queries run:** 6 (web fan-out over arXiv discovery, practitioner incident write-ups, chaos-engineering event coverage, agent news aggregators, observability vendor data; publisher-date checks on every row)

| # | Signal | Source URL | Date | Figure/Claim | Angle | Intensity |
|---|--------|-----------|------|--------------|-------|-----------|
| 1 | Crashed-agent recovery measured: only the conversation snapshot is lossless | https://arxiv.org/abs/2612.00477 | 2026-11-30 | Injects crashes into agents on TauBench and AppWorld under verified-deterministic inference: a conversation snapshot including tool results recovers losslessly at every crash depth (same outcome, token count, call sequence); without it recovery passes 78% of TauBench and 95% of AppWorld runs and costs 22–25% more tokens when it succeeds, with most of that cost re-work; failures stem from information that existed only in the lost dialogue — resetting the world does not help | checkpointing: what state you must persist is workload-dependent | 91 |
| 2 | Redundancy does not buy reliability: "More Agents, More Reliable?" | https://arxiv.org/abs/2611.07140 | 2026-11-04 | HIP-LLM + Bayesian-network framework over multi-agent failure logic: majority voting over three models protected against the weakest but did not clearly exceed the best; a voter failing on 5% of demands largely erases its advantage over the middle model; shared failures defeat all agents at once; "more agents yield a more defensible reliability claim, not automatically a more reliable system" | compound reliability math: the combining rule is itself a failure point | 88 |
| 3 | Chaos engineering for agents arrives as a named practice | https://www.conf42.com/Chaos_Engineering_2026_Uma_Mukkara_chaos_shipping_agents | 2026-12-03 | Conf42 Chaos Engineering 2026 (Dec 3, 2026): Harness's head of resilience testing presents "The Agent Ships Faster Than You Can Review" — agentic change velocity exceeds human review capacity, so resilience must be proven by experiment, not review: "predict the risk, rank it, prove it with an experiment, and gate the release on the evidence"; survey cited on stage: 82% of respondents had a production failure caused by code in the last six months, 62% ship AI-generated code without review, 35% say AI code reaches production before the team fully understands it | prevention layer: negative testing for non-deterministic systems | 71 |
| 4 | "Harness engineering" formalizes as a discipline | https://agentic-marketing.app/blog/daily-ai-agent-news-roundup-december-1-2026 | 2026-12-01 | Daily roundup (Dec 1, 2026) framing reliability engineering for agents as a distinct practice: failure modes unique to agentic systems are hallucination-driven invalid tool calls, state divergence across retry boundaries, context-window exhaustion mid-trajectory — "novel operational challenges" with no established SRE playbook | taxonomy: what SRE concepts transfer and which do not | 68 |
| 5 | Long-horizon runtime becomes an acquisition target | https://agentic.ai/news | 2026-12-04 | Poetic acquired Aneta (announced Dec 4, 2026) whose Long Research system ran 15 specialized agents for 2+ days per report; Aneta's founder joins to lead compiler and runtime work — the market is paying for long-horizon orchestration/runtime engineering, the same runtime layer signal 1 measures the recovery limits of | market pull for the runtime layer this vertical covers | 62 |

## Dated background (URLs for --check-briefs, not rows)
- https://arxiv.org/abs/2605.08563 — "Why Retrying Fails: Context Contamination in LLM Agent Pipelines" (submitted 2026-05-08, outside window): CCRM model, cascade ratio ε1/ε0 = 7.1 on SWE-bench Verified, IID model overestimates pass@3 by 17.4pp — background for the retry-contamination angle, not a row.
- https://arxiv.org/abs/2610.02994 — "Sentry: Learning to Recover from LLM Agent Failures at Test Time" (submitted Oct 2026, outside window): failure lessons are conditional knowledge; runtime recovery layer outperforms context-evolution baselines by ~37% — background for the recovery-layer angle.
- https://www.agentnative.dev/checklists/agent-observability-production-checklist — cites Datadog State of AI Engineering 2026 (April 2026, outside window): ~5% of AI model requests fail in production, ~60% of failures trace to capacity/rate limits, ~8.4M rate-limit errors in one month — background for the ambient failure rate.

**Dating note:** rows 1–2 carry arXiv `<published>` stamps (2026-11-30, 2026-11-04). Rows 3–6 are dated publications verified against the publisher's own date field. No prior-edition figures reused; the 2026-11-25 edition's rows (status-page incidents, incident-ledger lag, Apsis analyzer, RecordRoute attribution) are now outside the 30-day window and excluded.

## Candidate Synthesis Pairs


<!-- synthesis-seed:start -->
<!-- pair-seeding: helper=synthesize_topics.py rows=5 candidates=0 heuristic=- window=2026-11-09..2026-12-09 -->
> Advisory: mechanical pre-filter only. The Judge (`skills/virality_judge.md` §2.5) owns the collision vector
> and the >= 8 publish gate. `emergence_heuristic` is a hint, not a score; it cannot clear any gate.
> Seeded mechanically from this file's own rows by `python3 scripts/synthesize_topics.py --seed <this file>`; re-run it after adding or removing a signal row. The Judge scores the rows and writes the collision vector per `skills/virality_judge.md` §2.5.

_No mechanically valid pair. That is a legitimate answer, not a failure: the Judge may still find a synthesis this token layer cannot see._
<!-- synthesis-seed:end -->
