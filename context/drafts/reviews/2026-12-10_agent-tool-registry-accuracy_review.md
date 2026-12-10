# Review report — 2026-12-10_agent-tool-registry-accuracy_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-10_agent-tool-registry-accuracy_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 14 · citations: 6 · quotes: 0 · sources: 6
- reader-side critic: 1 holding defect(s), 2 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Agent accuracy is set by the tool registry — how many tools, how distinct, and whether they are mounted on demand — not by which model the team buys.

SHAPE: lead — state the argument and the two numbers that carry it (85%→45% collapse, 80%+ held by on-demand loading) ; At a glance — one plain paragraph naming subject, audience, finding ; tension (chronology of the evidence, May 2025 → 2026) — establish the dates once, in order, and show the mechanism (each added tool multiplies the ways to pick wrong) ; By the numbers — 2–3 figures the prose does not restate, placed after the mechanism ; tactical — what working teams are doing (RAG-MCP, MCP, one-job-per-tool, thin replies, the field anecdote) and what answers the open question next ; catch — the numbers come from different settings, never chain them, and the fetch step is itself a chooser.

NOT YET EARNED: the draft asserts the 41%→93% field result without flagging early that it is a field anecdote, not a paper figure — it does flag it, keep that. The lead and tension both quote the 85%→45% pair; the rewrite cites each figure once and refers back by concept. "What I find striking" is a borrowed cue; replace with an observation in my own words. The mechanism paragraph is stated but the cause-effect chain ("more tools → more descriptions in the window → more ways to misread → wrong pick") needs to be visible in one sentence. The 2026 study's caution about the rule-based chooser appears twice; keep it once, in tactical, and let the catch refer to it by concept.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 698 | 811 |
| sentence length mean | 17.8 | 20.5 |
| sentence length spread (sd) | 8.8 | 9.2 |
| rhythm health (0-1) | 0.846 | 0.713 |
| short sentences (<=8 words) | 11.1% | 8.1% |
| filler per 1,000 words | 0.0 | 1.23 |
| hedge per 1,000 words | 1.43 | 3.7 |
| abstraction per 1,000 words | 1.43 | 1.23 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 53.5 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Flow regressions against the draft

- rhythm health fell 0.846 -> 0.713 (mean 17.8 -> 20.5 words, sd 8.8 -> 9.2) — vary sentence length and break any run-on past 40 words
- filler density rose: 0.0 -> 1.23 per 1,000 words
- hedge density rose: 1.43 -> 3.7 per 1,000 words

## Advisories

- rhythm health fell 0.846 -> 0.713 (mean 17.8 -> 20.5 words, sd 8.8 -> 9.2) — vary sentence length and break any run-on past 40 words
- filler density rose: 0.0 -> 1.23 per 1,000 words
- hedge density rose: 1.43 -> 3.7 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 3, "rhythm_sd": [8.8, 9.2], "rhythm_health": [0.846, 0.713], "filler": [0.0, 1.23], "words": 811, "flesch": 53.5, "score": [true, 0, -3.66], "critic_fails": 1, "critic_advisories": 2}
```
