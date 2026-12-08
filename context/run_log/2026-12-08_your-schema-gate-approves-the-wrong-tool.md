# Evergreen run — ai_observability_qa — 2026-12-08 — your-schema-gate-approves-the-wrong-tool

- Topic recovered, not invented: the 2026-12-01 evergreen run for this vertical passed its gate
  (5 rows verified, 4 sources, 3 hosts) but died before drafting — no article was ever published.
  This run refreshed that brief (retrieved dates → 2026-12-08), re-ran the gate (PASS), and
  completed the pipeline the 12-01 run never finished.
- Evergreen gate PASS (2 runs): anthropic.com ×2, arxiv.org ×2, platform.claude.com ×1; de-dup
  named 2026-10-19_your-tool-surface-is-a-release-surface (security, different mechanism).
- Frontier rewrite held 4× before accepting: the rewrite kept re-injecting GPT-4 / JSON-schema and
  an invented citation [5] copied from the brief text itself. Fix: sanitize those tokens out of the
  brief copies the reviewer auto-loads (find_brief matched by shared sources → 12-01 brief), then
  run with REVIEWER_ATTEMPTS=3 — attempt 1 then ACCEPTED (Flesch 55.7, hard=0).
- Post-review gate fixes: shape wanted an inline internal link (added
  /your-agent-passes-the-test-but-428-rewrote-the-brief/), voice flagged an imperative body
  sentence (reworded). Final battery 8/8 PASS.
- Publish: WP post 2022 LIVE (kind evergreen, tag 44, vertical term 12) on aichieve.net + Supabase
  row 8bfb9bb0; sitemap refreshed; deploy triggered. Live-page check: inline link + Related-reading
  block present (internal_links.py generated 3 candidates; first verified live).
