# Review report — 2026-12-08_doordash-cut-ai-search-costs-98_final.md

- verdict: **ACCEPTED**
- draft: `2026-12-08_doordash-cut-ai-search-costs-98_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 10 · citations: 2 · quotes: 2 · sources: 2
- reader-side critic: 0 holding defect(s), 2 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: DoorDash cut its AI search bill by more than 98% not by changing models but by owning the seam — the interface where retrieval is chosen, cached and paid for — and that seam, not the model, is where enterprise cost control now lives.
SHAPE: lead — the finding in one breath, savings as an interface change; At a glance — plain 20-50 word box naming subject, audience, finding; tension — chronology of the problem (native search coupling, three named costs) and the fix (Decoupled Search Grounding gateway), dates/timeline stated once here; By the numbers — the two headline figures the prose does not restate; tactical — what the teams closest to it are doing now: retrieval depth as a knob, the parser-breaking behaviour, the Mistral Vibe drift line, what answers the open question next; catch — the limits (one workload, own traffic, vendor pricing, multi-step questions) plus the seam's own governance bill.
NOT YET EARNED: nothing in the draft overreaches, but the tension section needs the timeline stated once and cleanly (problem → build → evaluation), and the tactical section must keep the HotpotQA behavioural result as evidence about the seam, not a side anecdote. The "durable result" quote must stay attributed as the team's words.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 612 | 703 |
| sentence length mean | 14 | 16.1 |
| sentence length spread (sd) | 6.0 | 8.1 |
| rhythm health (0-1) | 0.476 | 0.863 |
| short sentences (<=8 words) | 23.8% | 23.1% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 0.0 | 0.0 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 50.7 (PASS) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Attempt trail

```
{"attempt": 1, "ok": true, "hard": 0, "regressions": 0, "rhythm_sd": [6.0, 8.1], "rhythm_health": [0.476, 0.863], "filler": [0.0, 0.0], "words": 703, "flesch": 50.7, "score": [true, 0, 3.1], "critic_fails": 0, "critic_advisories": 2}
```
