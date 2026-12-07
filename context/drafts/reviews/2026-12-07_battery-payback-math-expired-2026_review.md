# Review report — 2026-12-07_battery-payback-math-expired-2026_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-07_battery-payback-math-expired-2026_draft.md` · attempt kept: 3 of 3
- figures in the ledger: 31 · citations: 9 · quotes: 1 · sources: 9
- reader-side critic: 5 holding defect(s), 5 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The payback math homeowners saved in 2024 is dead on both legs — subsidies ended and battery prices rose in the same twelve months — so every 2026 quote needs to be rerun with today's inputs before signing.

SHAPE: Lead — the double reversal in one breath, naming both broken legs. At a glance — one plain paragraph, what the piece is about and for whom. Tension — the chronology, stated once and in order: the credit died, the state pool drained, the survey logged the second price rise on record; then the old stack repriced, then the money side at 7% loans. By the numbers — three figures the prose does not restate, placed after the price mechanism. Tactical — what the people closest to the story are watching: January 2027 China rebate removal, surviving utility rebates, the queue rule. Catch — storage still clears the hurdle for the right home on a steep time-of-use tariff; the honest rule is rerun the figures with 2026 inputs.

NOT YET EARNED: nothing claims beyond the brief; the arithmetic on the $14,000 job must stay framed as arithmetic on published inputs, not a forecast. The previous pass failed the first-person regex in tension and the catch, sat at Flesch 48, stacked four citation tags in one bullet, restated the Dec 31 and Feb 24 dates twice, and opened the closing on a loan rate the body had not introduced — all fixed below.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 845 | 786 |
| sentence length mean | 12.1 | 21.0 |
| sentence length spread (sd) | 5.9 | 9.5 |
| rhythm health (0-1) | 0.373 | 0.788 |
| short sentences (<=8 words) | 35.7% | 10.8% |
| filler per 1,000 words | 1.18 | 2.54 |
| hedge per 1,000 words | 2.37 | 1.27 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 52.1 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- <!-- nuanced-takeaway --> carries no first-person sentence — it currently opens "None of this argues that home storage stopped making sense. A home on a punishing time-of-use tariff — where the utility charges more at peak hours, s…". The body is one person commenting, so this section needs one observation, labelled opinion or attention cue in the writer's own words
- accessibility gate: undefined acronym(s): HEEHRA — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Flow regressions against the draft

- filler density rose: 1.18 -> 2.54 per 1,000 words

## Advisories

- filler density rose: 1.18 -> 2.54 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 4, "regressions": 1, "rhythm_sd": [5.9, 7.9], "rhythm_health": [0.373, 0.807], "filler": [1.18, 2.36], "words": 846, "flesch": 53.2, "score": [false, -4, 2.3], "critic_fails": 6, "critic_advisories": 3}
{"attempt": 2, "ok": false, "hard": 3, "regressions": 1, "rhythm_sd": [5.9, 10.5], "rhythm_health": [0.373, 0.595], "filler": [1.18, 2.2], "words": 908, "flesch": 48.0, "score": [false, -3, 0.86], "critic_fails": 1, "critic_advisories": 5}
{"attempt": 3, "ok": false, "hard": 2, "regressions": 1, "rhythm_sd": [5.9, 9.5], "rhythm_health": [0.373, 0.788], "filler": [1.18, 2.54], "words": 786, "flesch": 52.1, "score": [false, -2, 2.62], "critic_fails": 5, "critic_advisories": 5}
```
