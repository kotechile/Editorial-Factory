# Review report — 2026-12-03_dual-resident-form-8833-1000-fine_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-03_dual-resident-form-8833-1000-fine_draft.md` · attempt kept: 1 of 2
- figures in the ledger: 4 · citations: 4 · quotes: 0 · sources: 5
- reader-side critic: 3 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: When two countries' tax laws both claim you as a resident, the treaty tie-breaker cascade decides which country taxes you, and you must file Form 8833 to claim the treaty position or face a $1,000 penalty per failure.
SHAPE: Lead: introduces the dual-residency problem and the filing requirement; At a glance: summarizes the article's subject and key finding; The big picture: explains how dual residency arises, the four-test cascade, and the tax reclassification; By the numbers: presents key penalty and test-count figures; What I'd watch: discusses the practical steps, the centre-of-vital-interests test, and the expatriation tax risk; The catch: highlights the narrow scope of the treaty fix and its limits.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 603 | 767 |
| sentence length mean | 20.5 | 14.8 |
| sentence length spread (sd) | 8.4 | 6.3 |
| rhythm health (0-1) | 0.821 | 0.571 |
| short sentences (<=8 words) | 7.1% | 20.7% |
| filler per 1,000 words | 3.32 | 2.61 |
| hedge per 1,000 words | 3.32 | 3.91 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 48.8 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- section marker <!-- tension --> dropped
- section marker <!-- tactical-insight --> dropped
- section marker <!-- nuanced-takeaway --> dropped
- accessibility gate: Flesch 48.8 < floor 50.0 — the long words costing the score, each to be replaced or used once: resident, country, cascade, tie-breaker, position, country's, publication, nonresident, countries, penalty, failure, residency
- accessibility gate: keyword stuffing: 'form 8833' appears 5x in body (max 3)

## Flow regressions against the draft

- rhythm flattened: sentence-length sd 8.4 -> 6.3 (kept 75% of the draft's variance)
- rhythm health fell 0.821 -> 0.571 (mean 20.5 -> 14.8 words, sd 8.4 -> 6.3) — vary sentence length and break any run-on past 40 words
- hedge density rose: 3.32 -> 3.91 per 1,000 words

## Advisories

- rhythm flattened: sentence-length sd 8.4 -> 6.3 (kept 75% of the draft's variance)
- rhythm health fell 0.821 -> 0.571 (mean 20.5 -> 14.8 words, sd 8.4 -> 6.3) — vary sentence length and break any run-on past 40 words
- hedge density rose: 3.32 -> 3.91 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 5, "regressions": 3, "rhythm_sd": [8.4, 6.3], "rhythm_health": [0.821, 0.571], "filler": [3.32, 2.61], "words": 767, "flesch": 48.8, "score": [false, -5, -1.64], "critic_fails": 3, "critic_advisories": 1}
{"attempt": 2, "error": "frontier output truncated (finish_reason=length); raise max_tokens"}
```
