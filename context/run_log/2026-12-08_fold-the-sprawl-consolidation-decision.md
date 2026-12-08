# Run log — 2026-12-08 enterprise_tech_leadership evergreen

## Topic
Fold the Sprawl: When to Merge Microservices Back Into One (slug fold-the-sprawl-consolidation-decision).

Lead: vertical primary_angle "monolith vs microservices" + customer-truth Anecdote 2 (dozens of
services on a mid-sized team; deploys days→minutes after consolidation). The split half was
published 2026-10-20 (monolith-split-price-the-premium); this is the reverse decision.
GSC: 0 opportunities (bonus signal only).

## Brief + gate
- context/recon_proposals/2026-12-08_enterprise_tech_leadership_evergreen_brief.md — gate-brief
  PASS 2026-12-08T18:34Z. 5 rows / 3 sources / 3 hosts:
  1-2 segment.com/blog/goodbye-microservices/ (>140 services merged; 32→46 shared-lib changes/yr)
  3 web.archive.org snapshot of Prime Video case study (>90% infra cost cut, May 2023)
  4-5 nickcraver.com 2016 architecture edition (9 primary web servers; 500k concurrent websockets)
- Notes: primevideotech.com original now redirects to the Amazon hub — cite the archived snapshot.
  amazon.science variant unreachable to the verifier. dropbox.tech "network off the cloud" 404.
  Both dhh cloud-exit posts verified again but NOT used: 2026-10-06 repatriation article owns them.

## Draft → review → publish
- First review: 3 hard fails (first-person missing in nuanced-takeaway, Flesch 42.1, undefined
  AWS + Q&A) + 3 regressions (repetition, playbook-style tactical section). Hand-repaired draft
  (prose tactical, question-site wording, first-person opener).
- Second review: hard=2 (Flesch 49.7 vs 50 floor; rewrite re-injected "AWS"; through-line restated
  in 3 sections). Adopted the held rewrite and repaired by hand (per skill rule): "Amazon Step
  Functions" instead of AWS, "when services outnumber the people who own them", At a glance
  consolidation→merging. Flesch 50.2 PASS.
- Gate battery: accessibility / shape / critic / headline / sources / review_audit / voice /
  publish_gate all OK.
- publish.py: WP post 2025 status publish on cms.giniloh.com → aichieve.net, Supabase row
  f5de6c82-bc70-4292-99c2-0b1081065884, sitemap refreshed, featured media 2024, 3 stamped
  internal links. Reader page verified 200 with title, -1024 hero, og:image, inline
  /monolith-split-price-the-premium/ link (~100 s after push).

## Defect observed (not blocking)
- publisher's delivery line reported "0 internal link(s)" in the CMS body while the same run
  stamped 3 links and the live page serves them — the verifier's link count is wrong/late, not
  the artifact. Worth a probe if it recurs.

- verify.sh (run_pipeline finish) exits 1 on stale 2026-12-06 wellroost drafts missing markers —
  pre-existing, other verticals' leftovers (also noted by the 12-08 workstation run).
