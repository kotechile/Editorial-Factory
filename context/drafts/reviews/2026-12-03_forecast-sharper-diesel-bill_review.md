# Review report — 2026-12-03_forecast-sharper-diesel-bill_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-03_forecast-sharper-diesel-bill_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 10 · citations: 3 · quotes: 1 · sources: 3
- reader-side critic: 2 holding defect(s), 3 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: A sharper forecast only pays if the network can re-decide around it — Dollar Tree's $40M-per-dollar diesel exposure shows the cost side, and Bayer's AI-native framing shows why AI-enabled planning stacks can't touch it.

SHAPE: At a glance — one plain paragraph naming subject, audience and finding; The big picture — chronology then mechanism: fuel exposure is a network variable, AI-enabled vs AI-native is a decision-rights gap, and the vendor accuracy benchmark demonstrates the cap; By the numbers — three derived/stated figures not restated in prose; Where this bites first — what the people closest to the story are doing and what answers the question next; The catch — limits of each source, ending on the defensible claim.

NOT YET EARNED: the draft's tactical section slides into a reader playbook ("three moves follow") — recast as what operators are actually doing and what evidence would settle it; the glance box uses retired labelled bullets and restates the tactical section — rewrite as one plain paragraph; "the same week / two days earlier" needs the single ordered timeline stated once; the 14–56% range appears in the brief but not the draft — leave it out unless used carefully, since the DO-NOT-LOSE list doesn't carry it; MAPE is used without gloss — drop it or gloss it with meaning.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 848 | 897 |
| sentence length mean | 23.6 | 22.3 |
| sentence length spread (sd) | 11.6 | 12.5 |
| rhythm health (0-1) | 0.277 | 0.419 |
| short sentences (<=8 words) | 14.3% | 18.4% |
| filler per 1,000 words | 1.18 | 2.23 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 33.4 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- figure lost: 1 — the draft sentence: "**$40M per $1/gal:** Dollar Tree's CFO-stated annual cost of a single dollar move in diesel — "meaningful but manageable," in his words [1]."
- accessibility gate: Flesch 33.4 < floor 50.0 — the long words costing the score, each to be replaced or used once: forecast, million, planning, ai-native, decisions, network, accuracy, decision, glendinning, weissenfeld, ai-enabled, exposure
- accessibility gate: undefined acronym(s): EIA — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.
- accessibility gate: title missing SEO keyword: title 'Your Forecast Got Sharper. Your Diesel Bill Didn' must contain primary_keyword 'demand sensing ROI'

## Flow regressions against the draft

- filler density rose: 1.18 -> 2.23 per 1,000 words

## Advisories

- filler density rose: 1.18 -> 2.23 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 4, "regressions": 1, "rhythm_sd": [11.6, 12.5], "rhythm_health": [0.277, 0.419], "filler": [1.18, 2.23], "words": 897, "flesch": 33.4, "score": [false, -4, 0.09], "critic_fails": 2, "critic_advisories": 3}
```
