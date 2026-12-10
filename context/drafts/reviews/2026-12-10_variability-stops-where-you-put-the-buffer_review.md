# Review report — 2026-12-10_variability-stops-where-you-put-the-buffer_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-10_variability-stops-where-you-put-the-buffer_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 14 · citations: 3 · quotes: 2 · sources: 3
- reader-side critic: 2 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Variability stops at a deliberately placed decoupling buffer, not at a better forecast — so the placement decision (customer tolerance time plus the six demand-driven factors) comes before any accuracy spend.

SHAPE: lead — the forecast labels error, it does not stop it ; At a glance — one plain paragraph naming subject, audience, finding ; tension — the mechanism (MRP multiplies error up the BOM) and the simulation evidence, including the study's own caveat that position decides the win ; tactical — the zone arithmetic (Microsoft and practitioner examples), then the six placement factors, ending with the numbers block ; catch — one simulation not a guarantee, placement carries cost, and a decoupling buffer is not a bigger safety stock.

NOT YET EARNED: the At a glance box still uses the retired three-bullet schema; the numbers block sits before the arithmetic it summarizes; the tension section buries the study's caveat in a third quote where it should be the hinge; the "second trap" paragraph introduces the static-cushion contrast without grounding it earlier; internal-link anchors (427×, 32%, 1.32) must survive as facts, not just link text.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 952 | 1102 |
| sentence length mean | 15.8 | 17.9 |
| sentence length spread (sd) | 9.4 | 10.7 |
| rhythm health (0-1) | 0.843 | 0.818 |
| short sentences (<=8 words) | 25.5% | 23.2% |
| filler per 1,000 words | 2.1 | 2.72 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 1.05 | 0.91 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 44.6 (FAIL) |
| sections restating the through-line | 2 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- accessibility gate: Flesch 44.6 < floor 50.0 — the long words costing the score, each to be replaced or used once: forecast, planning, decoupling, customer, buffers, arithmetic, placement, inventory, variability, simulation, demand-driven, actually
- accessibility gate: undefined acronym(s): BOM, DDMRP, MRP — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Flow regressions against the draft

- filler density rose: 2.1 -> 2.72 per 1,000 words

## Advisories

- filler density rose: 2.1 -> 2.72 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 2, "regressions": 1, "rhythm_sd": [9.4, 10.7], "rhythm_health": [0.843, 0.818], "filler": [2.1, 2.72], "words": 1102, "flesch": 44.6, "score": [false, -2, -0.82], "critic_fails": 2, "critic_advisories": 4}
```
