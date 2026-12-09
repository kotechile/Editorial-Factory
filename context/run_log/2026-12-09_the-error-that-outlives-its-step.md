# Run log — 2026-12-09 the-error-that-outlives-its-step (agentic_resilience_failure, evergreen)

- Mode: evergreen (no 30-day window, no Judge). Topic from the vertical's `primary_angles`
  ("context poisoning mitigation") + founder-voice taxonomy bucket + persona infra_engineer.
- Brief: context/recon_proposals/2026-12-09_agentic_resilience_failure_evergreen_brief.md —
  gate PASS (3 sources / 3 hosts: arXiv 2503.13657v3 [1,600+ traces, 14 modes, +9.4% ChatDev],
  Chroma context-rot [18 models], Anthropic context engineering [1,000–2,000-token sub-agent
  returns]). De-dup: nearest prior 2026-12-09 snapshot article (crash restarts, not context).
- Draft → review: 7 review attempts across rewrites. Recurring holds and their fixes:
  - Flesch floor: rewrite inflates; trimming long words in the draft lifted 45.6 → 55.9.
  - Undefined acronyms: MAST came from the BRIEF text passed to the rewriter, not the draft —
    renamed "MAST/MAST-Data" out of the brief and the token stopped appearing. (Lesson recorded.)
  - Critic defects: "At a glance" must exist as its own plain paragraph; first-person sentence
    required in the tactical-insight section ("My rule is blunt:"); one intervention ≠ settled
    verdict (hedged); 3 citation tags in one visual "sentence" (bullets) → strip tags from bullets.
  - Voice gate: imperative "treat…" re-entered from the brief's decision sentence — reworded the
    brief to descriptive phrasing.
- Gate: 8/8 ok (accessibility, shape, critic, headline, sources, review_audit, voice, publish_gate).
  verify.sh PASS on the final; repo-wide `finish` still FAILs on anchor checks for working
  *_draft.md files (pre-existing, other runs).
- Publish: post 2095 LIVE on aichieve.net (kind evergreen, category 9), Supabase row
  e7c65a77-9b0c-4a54-8dfa-f929fecedd78, sitemap refreshed, auto-deploy pushed. Featured image
  long_lens_industry on flux-2/pro (5 credits, task 0cda36caec1a2002a229787a552394c8,
  sha256:99bf9c8f8ecbf17f7188ff0026ad0351, media 2097) — first illustration commission failed
  3× on art-director framing-rule refusals, succeeded on re-run; attached via
  `wp_draft.py --slug … --refresh-live` (publish.py has no such flag; its skip message lies about it).
- Internal links: generated block present (3 hints + Related reading); inline link to
  /agent-crash-snapshot-recovery-cost/ survives in the body.
