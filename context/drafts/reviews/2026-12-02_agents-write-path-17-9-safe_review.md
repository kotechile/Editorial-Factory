# Review report — 2026-12-02_agents-write-path-17-9-safe_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-02_agents-write-path-17-9-safe_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 16 · citations: 4 · quotes: 0 · sources: 4
- reader-side critic: 1 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: A probabilistic agent must never be the process that commits to a system of record — the write path needs a fixed code-side gate, which also turns out to be the cheaper way to run tool access.

SHAPE: lead — the 17.9-vs-93.4 gap and the gate it argues for, stated once, sharply ; At a glance — one plain paragraph naming the subject, the audience, the finding ; tension — the two benchmark ceilings (write side, read side) plus the token-cost evidence that the gate is also cheap, ending on "propose, never commit" ; By the numbers — three figures the prose does not restate ; tactical-insight — the field failures ($410k phantom stock, the mainframe lock fights) and what the teams that fixed it actually changed, plus the vendor-default cue ; the catch — the edges of every figure and when the gate is overhead.

NOT YET EARNED: the "one expert, not a panel" claim about the human reference is in the draft's catch but not in the source line — I kept it hedged as the draft had it, since the draft asserted it as reporting. The verified brief attached to this dispatch describes a California insurance moratorium and does not match the draft's subject, sources, or facts anywhere; it appears to be a mis-attached brief, and I have treated the draft's DO-NOT-LOSE figures and verbatim sources as authoritative. The draft also opens tension and tactical with near-identical framing and restates the gate argument three times — cut to one development. "Where I land is this" and "The cue I track now" are borrowed-sounding cues; rewritten in my own words.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 761 | 910 |
| sentence length mean | 16.0 | 19.9 |
| sentence length spread (sd) | 6.6 | 8.3 |
| rhythm health (0-1) | 0.681 | 0.865 |
| short sentences (<=8 words) | 11.4% | 2.3% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.31 | 1.1 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 55.8 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- accessibility gate: undefined acronym(s): DBA — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 1, "regressions": 0, "rhythm_sd": [6.6, 8.3], "rhythm_health": [0.681, 0.865], "filler": [0.0, 0.0], "words": 910, "flesch": 55.8, "score": [false, -1, 1.6], "critic_fails": 1, "critic_advisories": 4}
```
