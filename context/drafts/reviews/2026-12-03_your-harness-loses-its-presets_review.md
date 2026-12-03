# Review report — 2026-12-03_your-harness-loses-its-presets_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-03_your-harness-loses-its-presets_draft.md` · attempt kept: 2 of 2
- figures in the ledger: 17 · citations: 2 · quotes: 2 · sources: 2
- reader-side critic: 1 holding defect(s), 2 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The preset tier of agent harnesses — fixed prompts, timeouts and compaction thresholds — is being emptied from both ends, and what survives the model layer is a meter, a shell and a proof.
SHAPE: lead — the collision, two same-day papers, one deleted middle tier ; At a glance — what a harness is and what the two papers do to it ; The big picture — Freehand's eviction from above, `ext`'s from below, joined at decision rights ; By the numbers — three figures the prose does not restate, one metric per bullet ; Where this bites first — what architects and teams closest to this should do next and what answers the open question ; The catch — early results, conformance versus competence, the debuggability you still owe yourself.
NOT YET EARNED: the previous draft hedged its own argument (hedge density doubled) and let the catch open on "these results" with no antecedent; the date was re-explained in the closing; one bullet packed two figures. The catch needs a plain first-person observation. Keep every measured figure and citation intact.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 895 | 914 |
| sentence length mean | 13.1 | 18.5 |
| sentence length spread (sd) | 6.3 | 8.7 |
| rhythm health (0-1) | 0.473 | 0.963 |
| short sentences (<=8 words) | 27.5% | 13.5% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.12 | 1.09 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 50.3 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 1, "rhythm_sd": [6.3, 7.6], "rhythm_health": [0.473, 0.985], "filler": [0.0, 0.0], "words": 926, "flesch": 50.6, "score": [false, -1, 3.47], "critic_fails": 1, "critic_advisories": 3}
{"attempt": 2, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [6.3, 8.7], "rhythm_health": [0.473, 0.963], "filler": [0.0, 0.0], "words": 914, "flesch": 50.3, "score": [true, 0, 3.94], "critic_fails": 1, "critic_advisories": 2}
```
