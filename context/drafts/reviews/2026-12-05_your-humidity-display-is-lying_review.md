# Review report — 2026-12-05_your-humidity-display-is-lying_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-05_your-humidity-display-is-lying_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 17 · citations: 3 · quotes: 4 · sources: 3
- reader-side critic: 0 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The humidity number a homeowner acts on comes from the one instrument in the house nobody checks, and a free bag of damp table salt exposes its error in one evening — after which the set point should be a 30–50% band, not a single number.

SHAPE: lead — two displays in one room disagree by double digits, and the reader has been spending money on one of them; At a glance — one plain paragraph naming the subject, the reader and the finding; The big picture — why this instrument escapes audit: its reference chip's ±1.8%/2.5% tolerance is narrower than the errors that cost money, and both error directions have a price; By the numbers — three figures the argument turns on; What I'd watch — the salt test run correctly, the offset arithmetic, the band set point, and the drift to recheck; The catch — the test is free, the machine is not, and an honest display is its own reward.

NOT YET EARNED: the draft's "By the numbers" section is the procedure, not a numbers block, and the procedure belongs in the tactical section; the price and wattage figures sit in the catch without the payback logic being carried forward; "one of them is wrong by double digits" needs the tolerance facts nearby to land. The At a glance box reads like a compressed procedure rather than a description of the article. No dates exist to chronologize, so the single "state the timeline once" duty falls on the 6–8 hour test window.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 1093 | 993 |
| sentence length mean | 18.7 | 21.0 |
| sentence length spread (sd) | 16.7 | 11.7 |
| rhythm health (0-1) | 0.63 | 0.616 |
| short sentences (<=8 words) | 28.8% | 17.4% |
| filler per 1,000 words | 1.83 | 1.01 |
| hedge per 1,000 words | 3.66 | 3.02 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 1 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 52.8 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 7.7% | 8.3% |

## Flow regressions against the draft

- rhythm flattened: sentence-length sd 16.7 -> 11.7 (kept 70% of the draft's variance)

## Advisories

- rhythm flattened: sentence-length sd 16.7 -> 11.7 (kept 70% of the draft's variance)

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 1, "rhythm_sd": [16.7, 11.7], "rhythm_health": [0.63, 0.616], "filler": [1.83, 1.01], "words": 993, "flesch": 52.8, "score": [true, 0, 0.68], "critic_fails": 0, "critic_advisories": 1}
```
