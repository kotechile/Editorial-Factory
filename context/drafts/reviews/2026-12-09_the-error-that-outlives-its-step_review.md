# Review report — 2026-12-09_the-error-that-outlives-its-step_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-09_the-error-that-outlives-its-step_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 7 · citations: 3 · quotes: 3 · sources: 3
- reader-side critic: 0 holding defect(s), 2 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The most expensive agent failure is not a crash but a wrong value that the shared transcript keeps quoting back to the model — so every tool output must be verified or condensed at the boundary before the next step reads it.

SHAPE: lead — the step-4 anecdote, wrong value surviving a successful retry; At a glance — one plain paragraph naming the subject, reader and finding; tension (chronology) — the trace taxonomy with all three dated studies stated once, then the compounding mechanism (context rot), because the evidence that this is structural must be on the page before the prescription; By the numbers — the three figures the prose does not restate; tactical — the decision itself, trust-and-continue against verify-at-boundary, with the three boundary checks enumerated; catch — what the rule does not fix (checkpoint gap, well-formed wrong values) and the working rule, with no new concept introduced at the close.

NOT YET EARNED: the draft's "9.4% proves handed-down state matters more than the model" over-reads a single-framework, single-model intervention — keep it hedged as directional evidence. The "200 with an empty body" example is fine as an assertion example, not a measured fact. The internal link to snapshot recovery is kept as a plain reference.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 1054 | 988 |
| sentence length mean | 15.7 | 16.6 |
| sentence length spread (sd) | 9.0 | 9.3 |
| rhythm health (0-1) | 0.766 | 0.899 |
| short sentences (<=8 words) | 20.0% | 18.9% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 0.95 | 1.01 |
| abstraction per 1,000 words | 1.9 | 2.02 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 55.9 (PASS) |
| sections restating the through-line | 0 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [9.0, 9.3], "rhythm_health": [0.766, 0.899], "filler": [0.0, 0.0], "words": 988, "flesch": 55.9, "score": [true, 0, 1.03], "critic_fails": 0, "critic_advisories": 2}
```
