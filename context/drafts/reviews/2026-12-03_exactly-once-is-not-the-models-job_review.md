# Review report — 2026-12-03_exactly-once-is-not-the-models-job_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-03_exactly-once-is-not-the-models-job_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 15 · citations: 4 · quotes: 0 · sources: 4
- reader-side critic: 1 holding defect(s), 0 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: When an agent's write call fails in flight, the duplicate rate is set by the tool contract — keys, naming, bounded windows — not by the model or the prompt.

SHAPE: lead — the timeout moment and the headline split (28%→4%); At a glance — one plain paragraph naming subject, reader, finding; tension — what exactly-once means, what Limbo measured, why the wrapper helps, the 90% false success; By the numbers — three figures the prose does not restate; tactical — the naming lesson from RetryBench and what practitioners now put in the schema; catch — sandbox limits, the retention window, the link.

NOT YET EARNED: nothing missing, but the draft restates the lead in the tension section ("The winner was not the smartest model") and the wrapper mechanism arrives before the contract lesson is finished; reorder so the wrapper is evidence for the boundary argument, not a second argument. The 0.5% figure needs the two conditions kept distinct (lost acknowledgement vs in-flight) per note 2. The "two sibling models" line needs to stay attributed to RetryBench.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 796 | 814 |
| sentence length mean | 14.8 | 17.1 |
| sentence length spread (sd) | 7.9 | 9.2 |
| rhythm health (0-1) | 0.768 | 0.935 |
| short sentences (<=8 words) | 24.5% | 19.1% |
| filler per 1,000 words | 1.26 | 1.23 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 54.7 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [7.9, 9.2], "rhythm_health": [0.768, 0.935], "filler": [1.26, 1.23], "words": 814, "flesch": 54.7, "score": [true, 0, 1.37], "critic_fails": 1, "critic_advisories": 0}
```
