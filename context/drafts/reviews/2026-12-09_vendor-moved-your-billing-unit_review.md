# Review report — 2026-12-09_vendor-moved-your-billing-unit_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-09_vendor-moved-your-billing-unit_draft.md` · attempt kept: 2 of 2
- figures in the ledger: 16 · citations: 6 · quotes: 2 · sources: 6
- reader-side critic: 1 holding defect(s), 2 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Two vendors moved on the same fear in the same week — Amazon sold a cap on it, Cloudflare changed the unit it is measured in — and the unit, not the price, is what a build-vs-buy sheet now has to price.
SHAPE: lead — Amazon's Nov 30 relaunch of Amplify, one plan, spend caps; At a glance — one plain paragraph naming the subject and the finding; The unit moved — the Dec 1 Cloudflare switch as chronology and mechanism, event size to gigabytes, storage before intake, worked example, Log Explorer second meter; By the numbers — three figures the prose does not restate; Selling the antidote — why both moves answer agent-driven load, the Amazon price-point caution, what belongs in the buy column; The catch — the price cell now has a calendar, exit-price before renewal.
NOT YET EARNED: the draft's At a glance box was a second lead, not a description of the piece; the "URL" token fails the acronym gate and must be dropped; "this one" was elliptical; the spend-limits sentence stacked three prepositional phrases; rhythm had narrowed.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 827 | 1003 |
| sentence length mean | 15.3 | 17.3 |
| sentence length spread (sd) | 11.5 | 10.5 |
| rhythm health (0-1) | 0.726 | 0.776 |
| short sentences (<=8 words) | 34.0% | 23.6% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.21 | 1.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 51.4 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 1, "rhythm_sd": [11.5, 9.2], "rhythm_health": [0.726, 0.872], "filler": [0.0, 0.0], "words": 969, "flesch": 53.1, "score": [false, -1, 1.28], "critic_fails": 0, "critic_advisories": 2}
{"attempt": 2, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [11.5, 10.5], "rhythm_health": [0.726, 0.776], "filler": [0.0, 0.0], "words": 1003, "flesch": 51.4, "score": [true, 0, 0.53], "critic_fails": 1, "critic_advisories": 2}
```
