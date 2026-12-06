# 2026-12-06 — yard_robotics review run — HELD at review step

Outcome: NO PUBLISH. The review brief passed review_gate (12 rows, 2 hosts: eufy.com,
geardiary.com; products eufy E15 vs E15 Gen 2, both $1,799.99 as of 2026-12-06), but the
frontier rewrite was rejected three consecutive times at scripts/run_pipeline.py review
(article_reviewer.py):
1. attempt hard=2 — undefined acronyms (FAQ/FSD/RTK) + no first-person sentence in the
   nuanced-takeaway section; Flesch 51.0.
2. attempt hard=0 but regression=2 — hedge density 0.0→0.89, Flesch 45.0 < 50.
   (earlier attempt same shape: hedge 0→0.95)
3. attempt hard=1 — readability_critic structural defect + rhythm health 0.157→0.965.
Draft (2026-12-06_same-1799-one-mower-mows-more_draft.md) stays in context/drafts/; the
artifact is NOT publishable until a rewrite clears. No publish, no Supabase/CMS write.

Lesson candidate: when article_reviewer rejects a rewrite on prose variance (hedge
density, rhythm sd), the flakiest fix is a re-run; the cheapest fix is to pre-empt the
rewrite's failure modes in the draft (first-person cue in the verdict paragraph, no
all-caps acronyms anywhere, one figure stated once).
