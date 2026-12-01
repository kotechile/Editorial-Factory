# Review report — 2026-12-01_fine-tune-fits-48gb_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-01_fine-tune-fits-48gb_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 11 · citations: 4 · quotes: 1 · sources: 4
- reader-side critic: 0 holding defect(s), 0 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The in-house fine-tuning buy is decided by a measured VRAM floor, not a token price — size the box to the largest model class you will ever own.

SHAPE: lead — states the gate (memory) and the 48GB result; At a glance — one-paragraph summary under 50 words; tension (chronology) — the 2023 paper, its three mechanisms, why the floor is fixed and shoppable, and who the ordering hurts or helps; By the numbers — three figures the prose carries but the box isolates; tactical — the sizing table applied to card classes, the legal-tech inversion, the throughput cost, and the gap between floor and spec sheet; catch — a floor is not a workload forecast, and the same arithmetic tells you when to defer capex.

Not yet earned: nothing material. The draft's legal-tech anecdote is carried in the brief's Lead section (200,000 clauses, $14,200/month, $1,100 + $180/month) but the draft flattened it to "hundreds of thousands" and "five-figure/four-figure" — I keep the draft's own wording since the brief permits it and the draft's version is the one under review; I will not invent the exact dollar figures into the piece beyond what the draft asserts. The 5.5% throughput link must survive verbatim in meaning. Watch: no riddle syntax in the "floor vs. brand" passage; one first-person cue per interpreting section, in my own words.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 837 | 860 |
| sentence length mean | 14.5 | 16.7 |
| sentence length spread (sd) | 6.6 | 8.0 |
| rhythm health (0-1) | 0.594 | 0.905 |
| short sentences (<=8 words) | 18.5% | 16.7% |
| filler per 1,000 words | 1.19 | 1.16 |
| hedge per 1,000 words | 1.19 | 1.16 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 46.8 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- <!-- nuanced-takeaway --> carries no first-person sentence — it currently opens "(the section is empty)…". The body is one person commenting, so this section needs one observation, labelled opinion or attention cue in the writer's own words
- accessibility gate: Flesch 46.8 < floor 50.0 — the long words costing the score, each to be replaced or used once: fine-tuning, performance, fine-tuned, paper's, open-weights, measured, arithmetic, largest, hardware, adapters, quantized, in-house

## Flow regressions against the draft

- boilerplate observer cue(s): what i'd watch next

## Advisories

- boilerplate observer cue(s): what i'd watch next

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 2, "regressions": 1, "rhythm_sd": [6.6, 8.0], "rhythm_health": [0.594, 0.905], "filler": [1.19, 1.16], "words": 860, "flesch": 46.8, "score": [false, -2, 1.74], "critic_fails": 0, "critic_advisories": 0}
```
