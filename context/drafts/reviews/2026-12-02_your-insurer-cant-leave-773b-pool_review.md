# Review report — 2026-12-02_your-insurer-cant-leave-773b-pool_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-02_your-insurer-cant-leave-773b-pool_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 14 · citations: 0 · quotes: 0 · sources: 3
- reader-side critic: 1 holding defect(s), 3 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: California froze the exit door for 2,000 fire-zone households while the last-resort pool behind every contract nearly stopped growing in count but kept compounding in dollars — so the protection that still answers to a homeowner is the file built before the next emergency.
SHAPE: lead — the Nov 25 moratorium and its one-year window, stated once; At a glance — one plain paragraph naming the subject, who it concerns, the finding; tension/chronology — the FAIR Plan quarterly slowdown against rising exposure, with the assessment mechanism made visible; By the numbers — 2-3 figure bullets the prose does not restate; What I'd watch — the three dated actions from the people closest to the story (broker re-shop, mitigation paperwork, assessment line); The catch — the freeze protects a contract, not a premium, and the pool's math is the part the state cannot hold.
NOT YET EARNED: the draft's claim that carriers are "coming back" is properly hedged but must stay an inference, since the plan's page gives totals, not causes; the 29.1% rate increase and $28 fee are out of window and stay out; the SB 547 commercial extension needs its one-clause mechanism kept intact. The draft also buries the summary mid-piece — reorder so At a glance sits directly under the lead.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 851 | 918 |
| sentence length mean | 15.4 | 18.9 |
| sentence length spread (sd) | 9.6 | 11.5 |
| rhythm health (0-1) | 0.721 | 0.52 |
| short sentences (<=8 words) | 28.9% | 15.6% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 4.7 | 2.18 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 48.4 (FAIL) |
| sections restating the through-line | 0 | 1 |
| staccato paragraphs | 8.3% | 0.0% |

## Hard failures still present

- citation [1] invented — the draft has no such source marker
- citation [2] invented — the draft has no such source marker
- citation [3] invented — the draft has no such source marker
- accessibility gate: Flesch 48.4 < floor 50.0 — the long words costing the score, each to be replaced or used once: billion, households, quarter, california, perimeter, wildfire, insurers, policies, exposure, premium, homeowners, contract
- accessibility gate: undefined acronym(s): FAIR — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Flow regressions against the draft

- rhythm health fell 0.721 -> 0.52 (mean 15.4 -> 18.9 words, sd 9.6 -> 11.5) — vary sentence length and break any run-on past 40 words

## Advisories

- rhythm health fell 0.721 -> 0.52 (mean 15.4 -> 18.9 words, sd 9.6 -> 11.5) — vary sentence length and break any run-on past 40 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 5, "regressions": 1, "rhythm_sd": [9.6, 11.5], "rhythm_health": [0.721, 0.52], "filler": [0.0, 0.0], "words": 918, "flesch": 48.4, "score": [false, -5, -0.1], "critic_fails": 1, "critic_advisories": 3}
```
