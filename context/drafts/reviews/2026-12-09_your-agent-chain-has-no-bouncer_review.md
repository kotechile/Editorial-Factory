# Review report — 2026-12-09_your-agent-chain-has-no-bouncer_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-09_your-agent-chain-has-no-bouncer_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 5 · citations: 4 · quotes: 1 · sources: 4
- reader-side critic: 4 holding defect(s), 3 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: An agent chain is a synchronous call chain wearing a model, so it fails past the concurrency knee like any server — and the fix is the old RPC contract (per-hop deadlines, a bounded pool, a queue), not a better model.

SHAPE: lead — the absurd-sounding knee fact, then the claim that agent chains get none of the protections servers get ; At a glance — one plain paragraph naming subject, audience, finding ; The big picture (tension/chronology) — state the timeline once (2015 wiki finding → 100-slot default → December 2026 quota pages), explain the knee mechanism and why agents hit it faster, with one first-person cue ; By the numbers — 2–3 figures the prose does not restate, one metric per bullet ; The call (tactical) — the three controls, each earned by the evidence, one first-person cue ; The catch — why teams skip it and the Monday-morning audit, one first-person cue, no new concepts.

NOT YET EARNED: the draft's "Twenty agent jobs fan out into a few hundred open sessions" is an invented figure — replace with mechanism, no numbers. "A dozen long-running calls" per agent is likewise unearned; keep it qualitative. The draft buries the timeline (2015 finding, Dec 2026 quota checks) nowhere; it must be stated once, in the tension section. The "token-bucket burst" mention needs a plain gloss. No chronology section existed; it must be built from the brief's durability line without inventing events.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 967 | 1067 |
| sentence length mean | 21.2 | 18.8 |
| sentence length spread (sd) | 9.6 | 8.8 |
| rhythm health (0-1) | 0.774 | 0.946 |
| short sentences (<=8 words) | 9.7% | 7.3% |
| filler per 1,000 words | 1.03 | 0.0 |
| hedge per 1,000 words | 3.1 | 0.94 |
| abstraction per 1,000 words | 1.03 | 0.94 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 55.3 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [9.6, 8.8], "rhythm_health": [0.774, 0.946], "filler": [1.03, 0.0], "words": 1067, "flesch": 55.3, "score": [true, 0, 3.7], "critic_fails": 4, "critic_advisories": 3}
```
