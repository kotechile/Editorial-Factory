# Review report — 2026-12-08_where-the-automation-loop-lives_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-08_where-the-automation-loop-lives_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 7 · citations: 4 · quotes: 1 · sources: 4
- reader-side critic: 0 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Where a smart home's automation loop runs — vendor servers or hardware in the house — decides whether the house survives the vendor, and three closed cases (Revolv, Wink, Insteon) prove it.

SHAPE: lead — a $300 hub killed on purpose, not broken, and the one buying question; At a glance — plain box naming the ledger and the finding; tension — the three dated cases in strict order, then the mechanism that separates survivors from dead gear; By the numbers — three figures the prose carries; tactical — what the people closest to the story did and what the reader checks next, pointing to Home Assistant; catch — local control is not free, and three cases prove the failure mode exists, not that it strikes everyone.

NOT YET EARNED: nothing major; the draft's "vendor's death is your house's death" is asserted twice — the second restatement should become the Insteon evidence. The tactical section's "log out and see what works" is fine as a reported check, not a playbook. Watch the banned adverbs ("simply", "actually") — both appear in the draft.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 640 | 636 |
| sentence length mean | 21.5 | 20.7 |
| sentence length spread (sd) | 7.9 | 8.7 |
| rhythm health (0-1) | 0.599 | 0.652 |
| short sentences (<=8 words) | 4.0% | 11.5% |
| filler per 1,000 words | 3.12 | 0.0 |
| hedge per 1,000 words | 6.25 | 6.29 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 60.0 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [7.9, 8.7], "rhythm_health": [0.599, 0.652], "filler": [3.12, 0.0], "words": 636, "flesch": 60.0, "score": [true, 0, 3.52], "critic_fails": 0, "critic_advisories": 1}
```
