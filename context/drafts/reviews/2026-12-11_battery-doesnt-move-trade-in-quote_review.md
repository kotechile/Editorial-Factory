# Review report — 2026-12-11_battery-doesnt-move-trade-in-quote_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-11_battery-doesnt-move-trade-in-quote_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 17 · citations: 6 · quotes: 0 · sources: 0
- reader-side critic: 4 holding defect(s), 0 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The repair bill and the trade-in quote have stopped being one decision — a battery pays only on the phone you keep, and the hot refurb market pays for the phone you exit exactly as it stands.

SHAPE: Lead — the two monthly numbers, then the fine print that breaks them ; At a glance — one plain paragraph naming the finding ; The big picture — the keep-or-exit question, repair prices US/EU/Mac, the AppleCare+ free branch, dates stated once here ; By the numbers — three figures the prose does not restate ; What I'd watch — what the market people are doing and what answers the question next (Counterpoint's premium-price trend, the non-Apple-battery refusal reports) ; The catch — repair-on-exit is dead money, the rule, close.

NOT YET EARNED in the draft: the draft asserts "some buyback programs refuse a non-Apple battery" via Chargie but never grounds Chargie; the AppleCare+ "best deal Apple sells" opinion arrives before the keep-or-exit frame is set, so it reads as a plug; the Counterpoint findings are listed but not connected to why the quote ignores battery health — the causal chain needs to be explicit; the exit-side section buries the argument's pivot.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 696 | 862 |
| sentence length mean | 17.7 | 19.0 |
| sentence length spread (sd) | 9.1 | 10.6 |
| rhythm health (0-1) | 0.85 | 0.716 |
| short sentences (<=8 words) | 13.2% | 18.2% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.44 | 0.0 |
| abstraction per 1,000 words | 1.44 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 51.5 (PASS) |
| sections restating the through-line | 1 | 3 |
| staccato paragraphs | 0.0% | 0.0% |

## Flow regressions against the draft

- rhythm health fell 0.85 -> 0.716 (mean 17.7 -> 19.0 words, sd 9.1 -> 10.6) — vary sentence length and break any run-on past 40 words
- the through-line is restated in 3 sections (lead, nuanced-takeaway, tldr) — develop it, do not repeat it

## Advisories

- rhythm health fell 0.85 -> 0.716 (mean 17.7 -> 19.0 words, sd 9.1 -> 10.6) — vary sentence length and break any run-on past 40 words
- the through-line is restated in 3 sections (lead, nuanced-takeaway, tldr) — develop it, do not repeat it

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 2, "rhythm_sd": [9.1, 10.6], "rhythm_health": [0.85, 0.716], "filler": [0.0, 0.0], "words": 862, "flesch": 51.5, "score": [true, 0, -1.21], "critic_fails": 4, "critic_advisories": 0}
```
