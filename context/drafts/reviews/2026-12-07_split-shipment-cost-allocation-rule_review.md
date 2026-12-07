# Review report — 2026-12-07_split-shipment-cost-allocation-rule_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-07_split-shipment-cost-allocation-rule_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 12 · citations: 5 · quotes: 0 · sources: 5
- reader-side critic: 0 holding defect(s), 1 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Your promised service level is set by allocation rules, not inventory — a pull-based ATP that lets any order consume the protected buffer hands the scarce unit to the wrong customer, and the split shipment that follows adds a measured $6–$18 plus 30–73% on freight.
SHAPE: lead — states the thesis as a choice the reader's system is already making; At a glance — one plain paragraph naming subject, reader, finding; Why the buffer leaks — the mechanism, then the measured split costs, in that order (the draft buries the arithmetic behind the cost figures; reverse so costs land as consequences); By the numbers — 2–3 figures the prose does not restate; Where operators draw the line — the two written rules and the 15% signal; The catch — the visible cost vs hidden saving, the over-protection counter-argument, the durability of the arithmetic.
NOT YET EARNED: the draft asserts a "default in many order systems" for pull-based ATP without a source — keep it as the brief's framing, not a vendor claim. The 30–50% and 10–40% ranges arrive in one dense paragraph; give each its sentence so the direction of each figure survives. The catch's "renewals you did not lose show up nowhere" is the strongest earned line — it carries the section.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 798 | 808 |
| sentence length mean | 11.6 | 15.2 |
| sentence length spread (sd) | 5.5 | 8.3 |
| rhythm health (0-1) | 0.304 | 0.803 |
| short sentences (<=8 words) | 37.5% | 28.9% |
| filler per 1,000 words | 2.51 | 2.48 |
| hedge per 1,000 words | 0.0 | 1.24 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 55.0 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- <!-- tactical-insight --> carries no first-person sentence — it currently opens "The first is a named set-aside rule. The buffer is owned by a stated customer class, and the ATP math subtracts it before any order — including today'…". The body is one person commenting, so this section needs one observation, labelled opinion or attention cue in the writer's own words

## Flow regressions against the draft

- hedge density rose: 0.0 -> 1.24 per 1,000 words

## Advisories

- hedge density rose: 0.0 -> 1.24 per 1,000 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 1, "rhythm_sd": [5.5, 8.3], "rhythm_health": [0.304, 0.803], "filler": [2.51, 2.48], "words": 808, "flesch": 55.0, "score": [false, -1, 3.28], "critic_fails": 0, "critic_advisories": 1}
```
