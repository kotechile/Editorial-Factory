# Run log: expat_cross_border_relocation — 2026-12-03 — hungary-kills-golden-visa-portugal-bought-the-queue

## Verdict chain
- Gate: generation ON (supabase control).
- Radar: 5 in-window signals (Hungary repeal draft 11-04, bill T/1123 11-17, implementing decree 11-20; Portugal Resolution 213/2026 11-03 + AIMA 2025 volumes; Spain UGE tightening Nov).
- Seed: rows=5 candidates=0 (token layer blind to repeal-legislation ⨂ gazette-funding pair — the 2026-10-14 precedent class).
- Judge §2.5: Synthesis (Hungary legs ⨂ Portugal legs) E=9.0 A=9.0 S=8.5 → 8.8; best single (Hungary alone) 8.4; margin 0.4 ≥ 0.3 → synthesis wins, `synthesis: true` carried on artifact with both anchors.
- Fact check (dual-anchor): leg A verified against kormany.hu 74-page bill package PDF (fetched; contains "vendégbefektetői vízum … kivezetése" and §290/A verbatim: fee paid by 2026-12-31 = only old-rules protection; no extensions post-2027). Leg B verified against Diário da República Resolution 213/2026 in the browser tool (web_extract empty, archive.today captcha'd): "31 350 668,47 €" and "8 660 650,18 €" verbatim, plus the €8,000,000 RCM 151/2025 cap breach.
- Discrepancy resolved: bill number is T/1123 (parliament docket /irom43/01123); outboundinvestment.com and migronis.com say T/1121 — wrong; not cited.
- AIMA 527,211/337,880 figures NOT independently fetched (aima.gov.pt PDF unreachable from host, curl 000) — carried attributed to the agency's own report via Get Golden Visa, flagged non-load-bearing.
- Review: 4 loops. v1 Flesch 36.6 FAIL + AIMA acronym + playbook bullets; v2 shape/aim rework; v3 factual fixes (fourteen days not three weeks, family-permits line cut, sponsor detail dropped); v4 ACCEPTED (Flesch 50.3, hard=0).
- Gate: passed after internal link added site-relative ([Türkiye permit](/turkiyes-150k-permit-rents-a-country/)), Flesch 49.8→50 edge (trimmed "administrative"), source line audit (parlament.hu URL removed from sources — the gate fetches it and gets the CAPTCHA shell, reading it as "not the cited document"; replaced by Frederick citation).
- Publish: WordPress post 1922, status publish, vertical term 30, kind tag 43; Supabase row 3af36d5b-6a73-4134-9190-6d56a6fdf832; sitemap refreshed; auto-deploy pushed to origin/main.
- finish: verify.sh green (after anchor traceability fixes: kormany.hu URL added to signals row 2; getgoldenvisa URL into verified brief row 7; seed re-run).

## Gates
accessibility PASS (50.3) · article_shape PASS · readability_critic PASS · headline 100/100 · source_gate PASS (4 sources / 4 hosts) · review_audit PASS · voice PASS · publish_gate PASS.

## Follow-ups
- Reader front is a static rebuild — verify the live page (https://giniloh.com/hungary-kills-golden-visa-portugal-bought-the-queue/) once the Coolify deploy lands.
- Model Balance Guard cron still reads retired DeepSeek balance → 401 (pre-existing defect, unrelated to this run).
