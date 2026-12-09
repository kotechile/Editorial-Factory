# Review report — 2026-12-09_agent_pays_twice_crash_resume_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-09_agent_pays_twice_crash_resume_draft.md` · attempt kept: 2 of 2
- figures in the ledger: 8 · citations: 3 · quotes: 3 · sources: 3
- reader-side critic: 1 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Six agent frameworks' documented crash-resume re-executes a human-approved payment in every measured run, in the same month fleets of 2–100+ agents are declared the operating model — so the exactly-once guarantee must live in the enterprise fabric (idempotency, sagas), not in any framework's checkpoint.
SHAPE: lead — the collision in four sentences, no dates; At a glance — one plain paragraph under 50 words naming subject, audience, finding; tension (chronology) — the test mechanics and 140/140, the fleet essay, the Michigan corroboration, timeline stated once here; By the numbers — five bullets, one metric each, after the mechanism is explained; tactical — the 180/180 counter-test and the fabric patterns (idempotency key, saga), what to watch next; catch — the limits of the test, of Grimm as evidence, and of the fix itself.
NOT YET EARNED: nothing major; the draft re-explains the November 30 date in two sections — state it once. Bullets stack two figures per lead-in; the glance box runs 51 words. Rhythm drifted short and uniform.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 786 | 824 |
| sentence length mean | 15.9 | 17.8 |
| sentence length spread (sd) | 7.5 | 9.6 |
| rhythm health (0-1) | 0.839 | 0.863 |
| short sentences (<=8 words) | 16.7% | 19.5% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 2.54 | 4.85 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 50.3 (PASS) |
| sections restating the through-line | 2 | 2 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 1, "rhythm_sd": [7.5, 9.6], "rhythm_health": [0.839, 0.678], "filler": [0.0, 0.0], "words": 863, "flesch": 52.4, "score": [true, 0, -1.29], "critic_fails": 5, "critic_advisories": 1}
{"attempt": 2, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [7.5, 9.6], "rhythm_health": [0.839, 0.863], "filler": [0.0, 0.0], "words": 824, "flesch": 50.3, "score": [true, 0, 0.19], "critic_fails": 1, "critic_advisories": 1}
```
