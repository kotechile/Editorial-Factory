# Review report — 2026-12-03_prompt-caching-layout-economics_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-03_prompt-caching-layout-economics_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 11 · citations: 3 · quotes: 0 · sources: 3
- reader-side critic: 0 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The biggest input-cost lever in an agent stack is prompt layout, not model choice — put everything mutable at the end of the prompt or you forfeit a 30-to-50x cache discount on every call.
SHAPE: lead — the 30x number and the claim that layout, not model, sets it ; At a glance — one plain paragraph naming the subject, the reader, the finding ; The big picture (tension) — how prefix caching became a billed contract, what a cache hit means mechanically, and who it silently hurts ; By the numbers — the three provider price lines the prose does not restate ; What I'd watch (tactical) — the provider contracts compared in a matrix, the static-first rule, the two traps, the 70% FinOps threshold ; The catch — the discount is a stability contract, so the layout that earns it is the thing to watch.
NOT YET EARNED: the draft's "three waves" chronology is asserted without dates — keep it as provider sequence, not dated history; "Most caching budgets are being spent on misses" is an unquantified claim — soften to the mechanism, not a share we cannot source.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 627 | 969 |
| sentence length mean | 12.2 | 16.8 |
| sentence length spread (sd) | 5.3 | 8.5 |
| rhythm health (0-1) | 0.297 | 0.913 |
| short sentences (<=8 words) | 20.0% | 13.5% |
| filler per 1,000 words | 3.19 | 2.06 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 2.06 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 56.1 (PASS) |
| sections restating the through-line | 2 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [5.3, 8.5], "rhythm_health": [0.297, 0.913], "filler": [3.19, 2.06], "words": 969, "flesch": 56.1, "score": [true, 0, 6.06], "critic_fails": 0, "critic_advisories": 4}
```
