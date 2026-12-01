# Review report — 2026-12-01_your-164-watts-never-sleep_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-01_your-164-watts-never-sleep_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 17 · citations: 5 · quotes: 0 · sources: 5
- reader-side critic: 2 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: The cheapest way to see your house's hidden 164-watt always-on load is a clamp on the panel — but the default clamp uploads everything to a vendor cloud, so the instrument that makes your house legible to you first makes it legible to someone else.

SHAPE: lead — the 164 W / $165 / 65 devices figure, framed as measurement not guesswork ; At a glance — one plain paragraph naming the subject, the reader, and the finding ; tension — the standing evidence (May 2015 study, 70,000 meters, 2,750-home subset, 10-home audit) and the mechanism that makes only a panel clamp sufficient, with the 62301 definition of standby and why plug meters fail ; By the numbers — three unrestateed figures after the mechanism ; tactical — what the vendor's own spec says (24,000 samples/sec, ±2%, 200 A, no local API, 2.6–30.2 MB/day) and what the Wisconsin pilot showed changes in behavior (86→97%), plus the trigger to watch ; catch — the clamp finds money but does not save it; some always-on load is wanted, circuits are not devices, and ±2% makes it a diagnostic, not a bill.

NOT YET EARNED: the draft's "sub-2-year payback" from the brief never appears with its monitor-cost figure, so it stays out; the "$19 billion" headline figure is in the sources but not in the draft's measured list, so I leave it out; the Wisconsin pilot sentence lacks a citation tag in the draft — I keep the figure and add [5] since the source list carries it. The 2,750-home subset was buried mid-paragraph; it must survive. The glance box needs to name the subject and finding in under 50 words.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 776 | 808 |
| sentence length mean | 14 | 18.1 |
| sentence length spread (sd) | 7.6 | 8.5 |
| rhythm health (0-1) | 0.714 | 0.991 |
| short sentences (<=8 words) | 33.3% | 10.0% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.29 | 1.24 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 50.7 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [7.6, 8.5], "rhythm_health": [0.714, 0.991], "filler": [0.0, 0.0], "words": 808, "flesch": 50.7, "score": [true, 0, 2.25], "critic_fails": 2, "critic_advisories": 4}
```
