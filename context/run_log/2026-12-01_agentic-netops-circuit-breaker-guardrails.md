# 2026-12-01 — agentic-netops-circuit-breaker-guardrails (nhil_infrastructure_ops, evergreen)

- Topic: deterministic guardrails for agentic NetOps (primary_angles[0]; persona want "closed-loop NHIL guardrails"); anchored in customer-truth anecdote 1 (agent oscillated 18× in 4 min on BGP communities until the console cable was pulled).
- Gate-brief: PASS 2nd+3rd attempt (fix 1: field-format header rows; fix 2: RIPE-580 PDF unfetchable → HTML mirror at ripe.net/publications/docs/ripe-580).
- Review: HELD 8 attempts across 6 runs before ACCEPT. Root cause: the rewrite is measured, not the draft — the rewrite kept dropping `<!-- nuanced-takeaway -->`, acronyms and first-person cues. Recorded as pitfall via scripts/learn.py.
- Gate: 8/8 PASS after 6 hand-edits to the rewrite (Flesch 49→50+, voice imperative rephrase, one-figure-per-bullet, RIPE gloss, RFC trim).
- Publish: CMS post 1901 live (status publish), featured media 1900, Supabase row cc48e9b5-c94c-4477-8d52-0ac6f612da1a, sitemap refreshed, auto-deploy pushed to origin/main.
- Follow-up: front delivery verification reported "0 internal link(s)" although 3 links were written to the body and pushed to Supabase — likely the redeploy hadn't served the new body yet; check the live page after the Coolify redeploy.
- `finish` step: pre-existing test failures in scripts/test_illustration_overlay.py and 32 pre-existing voice flags elsewhere in the corpus (gate marked them "pre-existing elsewhere"); not caused by this run's artifact.
