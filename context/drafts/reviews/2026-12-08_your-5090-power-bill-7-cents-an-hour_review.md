# Review report — 2026-12-08_your-5090-power-bill-7-cents-an-hour_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-08_your-5090-power-bill-7-cents-an-hour_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 16 · citations: 5 · quotes: 0 · sources: 5
- reader-side critic: 0 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Electricity never decides the local-inference question — even a 575W flagship bills 7.7¢ per GPU-hour at its cap, an order of magnitude under the rental rate — so the decision variables are duty cycle and purchase price, not watts.

SHAPE: lead — the verdict and the flagship numbers; At a glance — one plain paragraph naming the subject, the reader and the finding; tension (chronology) — establish the timeline once (2025 cap, August 2026 benchmark, December 2 rental snapshot), then build the bill from watts × rate and set it against the rental leg; By the numbers — the three figures the prose does not restate; tactical — what the people closest to the story count instead of watts, and what to watch next; catch — the honest limits: the cap is a ceiling not a draw, the rental row expires, homes pay a premium.

NOT YET EARNED: the draft asserts the small rig is "an order of magnitude" cheaper without showing the arithmetic in prose; the 47¢ rental figure needs its comparison to the flagship's 7.7¢ made explicit rather than gestured at ("about a sixth"); the 4060 Ti load figures (63–130W, $74–153/yr) are in the brief but missing from the draft's prose — the "2¢ an hour" claim needs the load band to back it. The tactical section leans on a cross-link instead of reporting; give that space to the duty-cycle reasoning. The At a glance box must stay a plain paragraph under 50 words.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 650 | 827 |
| sentence length mean | 17 | 21.0 |
| sentence length spread (sd) | 12.6 | 11.5 |
| rhythm health (0-1) | 0.571 | 0.632 |
| short sentences (<=8 words) | 23.1% | 11.5% |
| filler per 1,000 words | 1.54 | 1.21 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 4.62 | 1.21 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 57.7 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [12.6, 11.5], "rhythm_health": [0.571, 0.632], "filler": [1.54, 1.21], "words": 827, "flesch": 57.7, "score": [true, 0, 0.82], "critic_fails": 0, "critic_advisories": 4}
```
