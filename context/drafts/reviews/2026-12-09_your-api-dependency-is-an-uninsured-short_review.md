# Review report — 2026-12-09_your-api-dependency-is-an-uninsured-short_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-09_your-api-dependency-is-an-uninsured-short_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 13 · citations: 3 · quotes: 2 · sources: 0
- reader-side critic: 2 holding defect(s), 5 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: A single uncached third-party API is an outage option you hold for the vendor, and the fabric that closes it — retry cap, local cache, second provider — costs a computable few engineer-days, which is rounding error against one bad afternoon.

SHAPE: lead — the one-wire image and the stakes in two sentences; At a glance — plain 40-word box naming subject, reader, finding; The big picture (tension) — the $85,000 incident, the $6,500 fix, then the pricing of the vendor bill ($0.005–$0.004, 3,000/min, $4,000–$5,000 a month) and the retry-storm mechanism with the 60-retries rule; By the numbers — the three figures that carry the arithmetic; What I'd watch (tactical) — the three-question audit leaders run and the fabric priced in engineer-days at $65.38/hr ($1,000 cache, $2,000–$3,000 fallback); The catch — the "uninsured short" framing, when the audit ends at zero, and the build-vs-buy reframed as whether insurance exists.

NOT YET EARNED: the draft asserts "the shape of it is common" without support — keep it as one reported case and say so. The $4,000–$5,000/month figure needs the per-call math visible. Rhythm was decent (mean 12.4, spread 7.1) — keep spread, avoid uniform 15-word sentences. Retired glance bullets must not return; the draft's glance-less structure must gain the box as second block. No dates to re-explain (evergreen), so the timeline rule is satisfied by dating each figure at its source in one place only.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 681 | 834 |
| sentence length mean | 12.4 | 16.3 |
| sentence length spread (sd) | 7.1 | 9.9 |
| rhythm health (0-1) | 0.553 | 0.789 |
| short sentences (<=8 words) | 37.8% | 30.0% |
| filler per 1,000 words | 1.47 | 0.0 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 56.7 (PASS) |
| sections restating the through-line | 0 | 1 |
| staccato paragraphs | 9.1% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [7.1, 9.9], "rhythm_health": [0.553, 0.789], "filler": [1.47, 0.0], "words": 834, "flesch": 56.7, "score": [true, 0, 3.36], "critic_fails": 2, "critic_advisories": 5}
```
