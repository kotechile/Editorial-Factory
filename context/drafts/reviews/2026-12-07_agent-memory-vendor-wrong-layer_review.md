# Review report — 2026-12-07_agent-memory-vendor-wrong-layer_held.md

- verdict: **HELD — do not publish**
- draft: `2026-12-07_agent-memory-vendor-wrong-layer_draft.md` · attempt kept: 1 of 1
- figures in the ledger: 15 · citations: 4 · quotes: 0 · sources: 4
- reader-side critic: 4 holding defect(s), 4 prose advisory(ies) (scripts/readability_critic.py)

## The reviewer's reading

THROUGH-LINE: Engineered agent-memory products sit in a middle tier that both ends of the stack are removing — smarter models querying raw logs beat them on recall, and the runtime layer is absorbing the session state they sold — so the durable things to own are the log and the substrate, not the vendor.

SHAPE: At a glance — one plain paragraph naming the subject, the two findings, and the squeeze on the middle tier; The two ends are closing in (tension) — the chronology of the week's three papers plus the runtime release, stated once in order, then the mechanism of why write-time compression loses and what the substrate does, with the DolphinBench comparison tabulated; By the numbers — the four figures the prose does not restate; What to watch (tactical) — what the architects closest to this are doing and which two answers land next; The catch — the audit explaining why the middle tier survived (recall-graded benchmarks), the second team's write-path critique, and the trap of the human-memory pitch.

NOT YET EARNED: the draft asserts the middle tier "is the part that goes" without showing the benchmark spread that proves it — the full DolphinBench table belongs on the page. The substrate paragraph implies but never states that snapshot-and-restore covers the same job memory vendors claim (idle-state persistence), and the $5.70 instance needs its meaning (what it replaces) made explicit. The 800-trace audit's L1/L2 distinction should be shown as a chain, not implied.

## What the rewrite did to the prose

| metric | draft | final |
|---|---|---|
| words | 626 | 892 |
| sentence length mean | 16.4 | 21.8 |
| sentence length spread (sd) | 8.3 | 9.6 |
| rhythm health (0-1) | 0.886 | 0.571 |
| short sentences (<=8 words) | 30.0% | 8.7% |
| filler per 1,000 words | 0.0 | 0.0 |
| hedge per 1,000 words | 1.6 | 1.12 |
| abstraction per 1,000 words | 0.0 | 0.0 |
| repeated 5-grams | 0 | 0 |
| sentences repeated verbatim | 0 | 0 |
| Flesch reading ease | — | 49.3 (FAIL) |
| sections restating the through-line | 1 | 1 |
| staccato paragraphs | 0.0% | 0.0% |

## Hard failures still present

- source line altered or dropped: https://cloud.google.com/blog/topics/ai-infrastructure/whats-new-in-ai-infrastructure-this-month
- accessibility gate: Flesch 49.3 < floor 50.0 — the long words costing the score, each to be replaced or used once: session, platform, product, december, substrate, benchmark, agent's, searching, serving, release, november, cloud's
- accessibility gate: undefined acronym(s): SQL — a brand or system name with no known full form cannot be glossed: DROP the all-caps token and write the plain noun instead ('the chipmaker', 'the GPU maker', 'the agency'). Do not invent an expansion and do not answer with a comma appositive — the gate reads both as an undefined acronym.

## Flow regressions against the draft

- rhythm health fell 0.886 -> 0.571 (mean 16.4 -> 21.8 words, sd 8.3 -> 9.6) — vary sentence length and break any run-on past 40 words

## Advisories

- rhythm health fell 0.886 -> 0.571 (mean 16.4 -> 21.8 words, sd 8.3 -> 9.6) — vary sentence length and break any run-on past 40 words

## Attempt trail

```
{"attempt": 1, "ok": false, "hard": 3, "regressions": 1, "rhythm_sd": [8.3, 9.6], "rhythm_health": [0.886, 0.571], "filler": [0.0, 0.0], "words": 892, "flesch": 49.3, "score": [false, -3, -2.23], "critic_fails": 4, "critic_advisories": 4}
```
