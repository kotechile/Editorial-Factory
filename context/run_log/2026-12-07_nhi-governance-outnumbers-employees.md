# 2026-12-07 — enterprise_ai_governance evergreen — nhi-governance-outnumbers-employees

## What shipped
- Brief: context/recon_proposals/2026-12-07_enterprise_ai_governance_evergreen_brief.md (gate PASS 18:03Z, 4 sources / 3 hosts)
- Final: context/drafts/2026-12-07_nhi-governance-outnumbers-employees_final.md (898 words, Flesch 63.2)
- CMS: post 1970, status publish, featured media 1974, kind evergreen, term 13
- Supabase row f7c42b76-d3c5-4e15-a27b-9e2cf4db30d7

## Notes / lessons
- Headline gate stack: title must (a) contain primary_keyword verbatim, (b) be <= 10 words, (c) score >= threshold. First two titles were held at CMS push ("12 words" = the keyword-prefixed title). Final: "Non-Human Identity Governance: Who Owns the Keys?" (81/100).
- publish.py --refresh-live does not exist on publish.py; the deliberate live-post refresh is `scripts/wp_draft.py --slug <slug> --refresh-live` (this also attached the featured media).
- illustration_creator needs a `slug:` frontmatter field (asset idempotency key) — the run's final had none and failed until it was added; slug was re-added by hand in both the published copy and the _final.
- `run_pipeline.py finish` sweep fails on unrelated stale drafts from 12-04..12-06 (missing markers); not this run's artifact — this run's artifact passed the `gate` battery.
