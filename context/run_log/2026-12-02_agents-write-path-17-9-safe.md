# Run log — 2026-12-02 — multi_agent_enterprise_fabric — evergreen

## Artifact
- `published/2026-12-02_agents-write-path-17-9-safe.md` — "Your Agent's Direct Write: 17.9% Safe"
- Thesis: a probabilistic agent must not be the process that writes to a system of record; the write
  path needs a deterministic mediation layer (schema checks, idempotency, audit), and the same gate
  cuts token cost (150,000 → 2,000 in Anthropic's example).
- Sources: DBA-Bench (arXiv 2607.22165v1, measured), MCP-Universe (arXiv 2508.14704, measured),
  Anthropic code-execution-with-MCP (vendor claim, dated), customer-truth field notes.
- Evergreen gate PASS 2026-12-02T18:05:55Z; all push gates pass; CMS post 1913 live on aichieve.net
  (vertical term 16, kind tag 'evergreen', featured media 1912); Supabase row 22a97a51 updated with
  the linked body.

## Notes
- 17.3%-of-outcome-passing-runs safety figure from a search snippet was NOT in the fetched v1 text —
  dropped before review (figure_evidence returned None). Zero-hallucination rule applied.
- Review held 3× before pass: Flesch floor (38.6 → 43.8 → 45.5 → rewrite to 55.8+), undefined
  acronyms (DBA, MCP), borrowed observer cues, a two-figure bullet. Final fix was by hand on the
  adopted held rewrite (rule: hard=0-with-flow → repair by hand).
- publish.py "0 internal link(s)" in its summary undercounts the hand-written site-relative inline
  link — the live page carries it (verified by curl).

## Lessons recorded via scripts/learn.py
- host: anthropic.com engineering blog fetches first try with figures in plain text.
- pitfall: verify a quoted figure against the fetched page text, not a search snippet, before it
  enters the draft.
