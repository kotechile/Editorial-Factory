# Review report — 2026-12-09_agent-crash-snapshot-recovery-cost_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-09_agent-crash-snapshot-recovery-cost_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 8 · citations: 3 · quotes: 0 · sources: 3
- reader-side critic: 0 holding defect(s), 0 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: A saved conversation snapshot is the cheapest reliability an agent operator can buy, because no-snapshot recovery pays a 22–25% token tax and fails outright on workloads whose state dies with the dialogue.

SHAPE: lead — the finding and its cost in one breath, with the failure mode named; At a glance — one plain paragraph, under 50 words; tension (chronology) — the study's method, then the crash tax, then why the failures happen, then the voting paper as the second leg; By the numbers — three one-metric bullets after the mechanism is explained; tactical-insight — what the closest teams are doing (persistence boundary, workload audit, release gate) and what answers the open question next; nuanced-takeaway — the lossless result is conditional on a deterministic rig, the workload finding cuts both ways, and only an experiment settles which camp your task is in.

NOT YET EARNED: the draft leans on the survey figures slightly as if they measure agent reliability; the brief flags them as texture, so they must stay colour, never load-bearing. The "22–25% more tokens" needs the mechanism (re-work) visible in the same breath. The link to the hub in the tension section is an unexplained aside — cut it.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 942 | 974 |
| sentence length mean | 24.8 | 22.4 |
| sentence length spread (sd) | 11.2 | 11.1 |
| rhythm health (0-1) | 0.363 | 0.517 |
| short sentences (<=8 words) | 2.9% | 10.0% |
| filler per 1,000 words | 2.12 | 1.03 |
| hedge per 1,000 words | 1.06 | 1.03 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 38.6 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- accessibility gate: Flesch 38.6 < floor 50.0 — the long words costing the score, each to be replaced or used once: snapshot, recovery, dialogue, crashed, production, workloads, reliability, resumed, running, tool-calling, outside, crashes

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 0, "rhythm_sd": [11.2, 11.1], "rhythm_health": [0.363, 0.517], "filler": [2.12, 1.03], "words": 974, "flesch": 38.6, "score": [false, -1, 2.34], "critic_fails": 0, "critic_advisories": 0}
```
