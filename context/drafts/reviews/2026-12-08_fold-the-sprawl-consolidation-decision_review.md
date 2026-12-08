# Review report — 2026-12-08_fold-the-sprawl-consolidation-decision_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-08_fold-the-sprawl-consolidation-decision_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 6 · citations: 5 · quotes: 0 · sources: 5
- reader-side critic: 0 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: When the team is smaller than the service estate, folding services back into one deployable is the measured, cheaper move — and three first-party accounts put numbers on it.
SHAPE: lead — the two headline measurements in one breath; At a glance — plain paragraph naming the subject and the finding; The big picture — the three cases in chronological order (Segment 2018, Prime Video 2023, Stack Overflow 2016 as the standing proof), ending on the headcount rule; By the numbers — the five figures the prose does not restate; What I'd watch — the three levers the folding teams actually used; The catch — what the fold costs and where it fails.
NOT YET EARNED: the draft's At a glance sits at the foot and uses retired labelled bullets — must move under the lead and become one plain paragraph. The tactical section's "one org in the field file" anecdote is from the brief's customer-truth, not a cited source — keep it attributed to the desk's reporting, not dressed as a citation. The 32-to-46 figure appears only in By the numbers; the prose should carry it once so the velocity claim is earned. The cold-cache mechanism is asserted without its cause spelled out; the chain must be visible.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 949 | 974 |
| sentence length mean | 16.6 | 17.9 |
| sentence length spread (sd) | 8.5 | 8.7 |
| rhythm health (0-1) | 0.901 | 0.896 |
| short sentences (<=8 words) | 23.8% | 14.0% |
| filler per 1,000 words | 1.05 | 0.0 |
| hedge per 1,000 words | 0.0 | 1.03 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 49.7 (FAIL) |
| sections restating the through-line | 4 | 3 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- accessibility gate: Flesch 49.7 < floor 50.0 — the long words costing the score, each to be replaced or used once: service, services, segment, engineers, monoliths, folding, overhead, architecture, distributed, video's, overflow's, engineering
- accessibility gate: undefined acronym(s): AWS — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Flow regressions against the draft

- hedge density rose: 0.0 -> 1.03 per 1,000 words
- the through-line is restated in 3 sections (lead, tension, tactical-insight) — develop it, do not repeat it

## Advisories

- hedge density rose: 0.0 -> 1.03 per 1,000 words
- the through-line is restated in 3 sections (lead, tension, tactical-insight) — develop it, do not repeat it

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 2, "regressions": 2, "rhythm_sd": [8.5, 8.7], "rhythm_health": [0.901, 0.896], "filler": [1.05, 0.0], "words": 974, "flesch": 49.7, "score": [false, -2, -0.61], "critic_fails": 0, "critic_advisories": 4}
```
