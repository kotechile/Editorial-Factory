#!/usr/bin/env python3
"""One-shot Story Drafter — replaces the agent turns of skills/story_draft.md.

Input : the day's `_verified_brief.md` (+ the term table from skills/executive-editor.md).
Output: `context/drafts/YYYY-MM-DD_<slug>_draft.md`, then the two pre-tune gates the skill
        requires (`readability_critic.py --check` + `check_accessibility.py`) run by the
        script, not by agent turns.

    python3 scripts/story_drafter.py --vertical supply_chain
    python3 scripts/story_drafter.py --brief context/recon_proposals/<file>_verified_brief.md
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import frontier_llm  # noqa: E402

SKILL = ROOT / "skills" / "story_draft.md"
GLOSS = ROOT / "skills" / "executive-editor.md"
DRAFTS = ROOT / "context" / "drafts"
VERTICALS = ROOT / "context" / "verticals.json"


def discover_brief(vertical: str, day: str) -> pathlib.Path | None:
    hits = sorted(RECON_BRIEF.glob(f"{day}_{vertical}_verified_brief.md"))
    return hits[-1] if hits else None


RECON_BRIEF = ROOT / "context" / "recon_proposals"


def term_table() -> str:
    """The gated-term table is what check_accessibility hard-fails on — carry it verbatim."""
    text = GLOSS.read_text()
    m = re.search(r"## 5\. The gated terms.*?(?=\n## )", text, re.S)
    return m.group(0) if m else ""


def run(cmd: list[str]) -> tuple[int, str]:
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=300)
    return r.returncode, (r.stdout + r.stderr).strip()


def main() -> int:
    ap = argparse.ArgumentParser(description="Draft the article from the verified brief — 1 call")
    ap.add_argument("--vertical", required=True)
    ap.add_argument("--brief", default="")
    ap.add_argument("--day", default=dt.date.today().isoformat())
    ap.add_argument("--model", default=frontier_llm.TEXT_MODEL)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--no-gates", action="store_true", help="skip the readability/accessibility run")
    ap.add_argument("--tag", default="", help="suffix for the output filename (pilot runs)")
    args = ap.parse_args()

    brief_path = (pathlib.Path(args.brief) if args.brief
                  else discover_brief(args.vertical, args.day))
    if not brief_path or not brief_path.exists():
        print(f"no verified brief for {args.vertical} on {args.day} — run brief_verifier.py first")
        return 2
    brief_text = brief_path.read_text()

    v = {x["id"]: x for x in json.loads(VERTICALS.read_text())["verticals"]}.get(args.vertical, {})
    persona = v.get("target_persona", "reader")
    domain = v.get("target_domain", "")
    links = ""
    links_path = ROOT / "context" / "internal_links.json"
    if links_path.exists():
        links = f"Internal-link candidates (pick exactly one `live` entry):\n{links_path.read_text()[:3000]}"

    prompt = f"""You are the desk's Story Drafter. Assemble the verified brief below into the
structural draft. The full drafting law follows; obey it exactly — deterministic gates hold the
result at the push.

=== DRAFTING LAW (skills/story_draft.md, complete) ===
{SKILL.read_text()}
=== END LAW ===

=== GATED TERM TABLE (skills/executive-editor.md §5 — gloss every term at first use, in that
sentence, or the accessibility gate hard-fails) ===
{term_table()}
=== END TABLE ===

=== RUN INPUTS ===
Vertical: {args.vertical} ({v.get('label', '')}) · date: {args.day}
Persona: {persona} · surface: {domain}
{links}

The verified brief (the ONLY evidence set — any claim not in it is written [NEEDS-SOURCE]):
{brief_text}
=== END INPUTS ===

Write the complete draft now: YAML frontmatter (title, vertical: {args.vertical}, kind: news,
archetype: news, persona: {persona}, one_big_thing, date: {args.day}, slug, meta_title,
meta_description, empty image_* keys — plus `synthesis: true` and both anchor `sources:` URLs
when the brief is a synthesis) and the body with all five section markers verbatim
(<!-- lead -->, <!-- tldr -->, <!-- tension -->, <!-- tactical-insight -->,
<!-- nuanced-takeaway -->) in the §2 house order, `## By the numbers` after the mechanism,
the `## Sources` vertical list, and ONE inline internal link `[text](/slug/)` chosen from the
live candidates. Output ONLY the draft file, nothing else."""

    print(f"drafter: {brief_path.name}  (1 frontier call)")
    out = frontier_llm.chat(prompt, model=args.model, max_tokens=32000,
                            temperature=0.5, timeout=args.timeout,
                            thinking=False, stage=f"draft:{args.vertical}")

    def gates(text: str) -> tuple[bool, str, pathlib.Path]:
        m_slug = re.search(r"^slug:\s*['\"]?([\w-]+)", text, re.M)
        s = m_slug.group(1) if m_slug else args.vertical
        if args.tag:
            s = f"{s}-{args.tag}"
        p = DRAFTS / f"{args.day}_{s}_draft.md"
        p.write_text(text.strip() + "\n")
        if args.no_gates:
            return True, "(gates skipped)", p
        rc1, o1 = run(["python3", "scripts/readability_critic.py", "--check", str(p)])
        rc2, o2 = run(["python3", "scripts/check_accessibility.py", str(p)])
        return rc1 == 0 and rc2 == 0, f"== readability_critic ==\n{o1}\n== accessibility ==\n{o2}", p

    ok, report, out_path = gates(out)
    attempts = 1
    while not ok and attempts < 3:
        attempts += 1
        print(f"attempt {attempts}: gates held the draft — one repair pass with the findings")
        repair_prompt = f"""The draft below FAILED the desk's deterministic gates. Fix every finding and
return the COMPLETE corrected draft (frontmatter + full body), nothing else. Same law as before:
{prompt}

=== THE FAILED DRAFT ===
{out}
=== GATE FINDINGS (fix every FAIL, treat WARNINGs as advisories) ===
{report}
=== HOW TO RAISE FLESCH (the only lever that works: WORD CHOICE, not splitting) ===
Swap every long technical word for the everyday one ("approximately"→"about", "additionally"→
"and", "subsequently"→"then", "utilize"→"use", "comprise"→"make up"). Cut 2–4 words from every
sentence over 22 words. Keep all figures, names, [n] citations and the house structure intact.
=== END ==="""
        out = frontier_llm.chat(repair_prompt, model=args.model, max_tokens=32000,
                                temperature=0.3, timeout=args.timeout,
                                thinking=False, stage=f"draft-repair:{args.vertical}")
        ok, report, out_path = gates(out)

    print(f"wrote {out_path}")
    print(report)
    print(f"PASS — cleared both pre-tune gates after {attempts} call(s)"
          if ok else f"HOLD — still failing after {attempts} call(s); findings above")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
