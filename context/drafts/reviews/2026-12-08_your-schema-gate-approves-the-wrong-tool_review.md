# Review report — 2026-12-08_your-schema-gate-approves-the-wrong-tool_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-08_your-schema-gate-approves-the-wrong-tool_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 23 · citations: 4 · quotes: 0 · sources: 0
- reader-side critic: 0 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: A schema-compliance gate cannot catch the dominant agent failure — a well-formed call to the wrong tool — so the release gate must assert which tool was called, against a frozen distractor catalog.

SHAPE: lead — the scene of a green gate shipping a wrong-tool call, plus the two numbers that frame it ; At a glance — one plain paragraph naming subject, audience, finding ; The big picture — chronology stated once (Gorilla 2023 → catalog sweep 2026 → Anthropic's December 2026 numbers), then the mechanism: clutter degrades picking while format stays clean ; By the numbers — three figures the prose does not restate ; What I'd watch — what the closest actors (Anthropic, the sweep authors, the field teams) are doing and what answers the open question next ; The catch — the deterministic gate to run instead, its limits, and the durable rule.

NOT YET EARNED: the draft's "6-point gap" claim arrives without its source sentence fully shown — it is supported by the brief (BFCL full 370-function registry, FK=5 shortlist) and must be carried with that anchor. The 35-tool anecdote is a customer-truth anecdote, not a paper figure; keep it attributed as a field result, not a study. The "191,300 vs 122,800 tokens" pair is in the source table but not the draft's DO-NOT-LOSE list; safe to include with the 95% claim or leave out — I leave it out to keep the 85%/95% pair clean.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 824 | 993 |
| sentence length mean | 16.2 | 18.1 |
| sentence length spread (sd) | 9.2 | 9.6 |
| rhythm health (0-1) | 0.875 | 0.996 |
| short sentences (<=8 words) | 22.4% | 17.3% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 55.7 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [9.2, 9.6], "rhythm_health": [0.875, 0.996], "filler": [0.0, 0.0], "words": 993, "flesch": 55.7, "score": [true, 0, 0.97], "critic_fails": 0, "critic_advisories": 1}
```
