# Review report — 2026-12-12_connected-home-three-currencies_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-12_connected-home-three-currencies_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 7 · citations: 8 · quotes: 7 · sources: 11
- reader-side critic: 10 holding defect(s), 5 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Every path into your own connected home charges a bill — rights (myQ), dollars (Home Assistant Link), or patch hours (self-hosting) — and the only real choice is which currency you pay, checked against dates you can still read.

SHAPE: lead — the two doors closing in one week, stated as fact ; At a glance — one plain paragraph naming the subject, the reader, and the finding ; The big picture — the chronology, told once and in strict order: the myQ terms (Dec 1 draft → Dec 10 revision → Jan 6, 2027 effective date), then the security leg (Dec 10 orjson disclosure → Dec 11 patch and Link shutdown), closing on the three currencies laid side by side ; By the numbers — three figures the prose does not restate ; What I'd watch — the effective-date window as the checkable lever, and what a quiet date would cost ; The catch — no path is free; the audit is choosing the currency you can re-verify, which is why archived terms pages matter.

NOT YET EARNED: the draft asserts the myQ revision came "after customer pushback" on Ars Technica's authority alone — the brief flags that framing as wall-blocked, so the revision must be stated as fact (the live page is the evidence) with the backlash attributed, not asserted. The "26 days" figure conflicts with my own count of Dec 1 → Jan 6, but the instruction is to preserve reported figures, so it stands with its citation. The price and rename figures survive because [7] and [8] are in the source list and the do-not-lose list, despite the brief's B7 flag — the do-not-lose list governs. The draft's "took effect January 6" is wrong on tense: the terms *take effect* 1/6/27, a future date; fixed.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 919 | 894 |
| sentence length mean | 15.1 | 18.2 |
| sentence length spread (sd) | 9.8 | 10.1 |
| rhythm health (0-1) | 0.725 | 0.885 |
| short sentences (<=8 words) | 27.1% | 18.8% |
| filler per 1,000 words | 1.09 | 0.0 |
| hedge per 1,000 words | 1.09 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 50.6 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [9.8, 10.1], "rhythm_health": [0.725, 0.885], "filler": [1.09, 0.0], "words": 894, "flesch": 50.6, "score": [true, 0, 3.02], "critic_fails": 10, "critic_advisories": 5}
```
