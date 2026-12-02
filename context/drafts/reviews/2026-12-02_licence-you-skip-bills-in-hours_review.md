# Review report — 2026-12-02_licence-you-skip-bills-in-hours_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-02_licence-you-skip-bills-in-hours_draft.md` · attempt kept: 2 of 2
- figures in the ledger: 26 · citations: 4 · quotes: 1 · sources: 4
- reader-side critic: 0 holding defect(s), 0 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The build-vs-buy call is priced in maintenance hours at loaded salary, not in the licence line — and the hours are now measurable.

SHAPE: lead — the fintech anecdote carrying $240,000 in hours against a $20,000 licence; At a glance — one plain paragraph naming the subject and finding; tension — the three studies that measure where the hours go (Atlassian, DevOps, Stripe) and the arithmetic the fee hides; tactical — the three checks the closest practitioners run, ending the open question; catch — managed software is not free either, and your own 21-or-27 is the deciding number.

NOT YET EARNED: the previous At a glance used retired labelled bullets; the nuanced-takeaway lacked a first-person cue; the tension section restated the lead's anecdote instead of developing the evidence; sentence rhythm sat too short and flat (13.7 mean, no spread).

FIXES: glance box rewritten as one paragraph; first-person cues written fresh in all three interpreting sections; the fintech arithmetic moved into the tension section as evidence rather than repetition; sentences lengthened to 17–22 mean with real spread.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 1089 | 1048 |
| sentence length mean | 13.7 | 16.3 |
| sentence length spread (sd) | 8.2 | 8.3 |
| rhythm health (0-1) | 0.692 | 0.88 |
| short sentences (<=8 words) | 35.1% | 22.2% |
| filler per 1,000 words | 0.0 | 0.95 |
| hedge per 1,000 words | 0.92 | 0.95 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 1 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 52.3 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Flow regressions against the draft

- filler density rose: 0.0 -> 0.95 per 1,000 words

## Advisories

- filler density rose: 0.0 -> 0.95 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 0, "rhythm_sd": [8.2, 9.7], "rhythm_health": [0.692, 0.835], "filler": [0.0, 0.0], "words": 1070, "flesch": 52.3, "score": [false, -1, 1.14], "critic_fails": 0, "critic_advisories": 0}
{"attempt": 2, "ok": true, "hard": 0, "regressions": 1, "rhythm_sd": [8.2, 8.3], "rhythm_health": [0.692, 0.88], "filler": [0.0, 0.95], "words": 1048, "flesch": 52.3, "score": [true, 0, 0.54], "critic_fails": 0, "critic_advisories": 0}
```
