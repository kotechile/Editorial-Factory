#!/usr/bin/env python3
"""One-shot Virality Judge (Loop 1 gate) — replaces the agent turns of skills/virality_judge.md.

Input : the day's `_signals.md` (with its seeded Candidate Synthesis Pairs block) plus the
        de-dup context gathered mechanically below.
Output: `context/recon_proposals/YYYY-MM-DD_<vertical>_angle_brief.md` — one frontier call.

The full scoring law (§2, §2.5, §3, §3.5) is embedded verbatim from the skill file so the
model reads exactly what the agent used to read; the script adds only mechanical work that an
agent would otherwise burn turns on: de-dup harvesting and the anchor/format checks that
`synthesize_topics.py --check-briefs` would otherwise red at the build.

    python3 scripts/signal_judge.py --vertical supply_chain
    python3 scripts/signal_judge.py --signals context/recon_proposals/2026-12-05_supply_chain_signals.md
    python3 scripts/signal_judge.py --vertical supply_chain --dry-run   # print the prompt
"""
from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import frontier_llm  # noqa: E402

SKILL = ROOT / "skills" / "virality_judge.md"
RECON = ROOT / "context" / "recon_proposals"
PUBLISHED_LOG = ROOT / "context" / "published_log.md"
VERTICALS = ROOT / "context" / "verticals.json"


def _verticals() -> dict:
    import json
    return {v["id"]: v for v in json.loads(VERTICALS.read_text())["verticals"]}


def discover_signals(vertical: str, day: str) -> pathlib.Path | None:
    hits = sorted(RECON.glob(f"{day}_{vertical}_signals.md"))
    return hits[-1] if hits else None


def dedup_context(vertical: str) -> str:
    """Prior winners for this vertical (30 days) + same-front siblings (7 days) + published rows."""
    parts: list[str] = []
    today = dt.date.today().isoformat()
    for brief in sorted(RECON.glob(f"*_{vertical}_angle_brief.md"))[-6:]:
        if brief.name.startswith(today) or "_pilot" in brief.name:
            continue  # same-day briefs are this run's own output, not prior-cycle context
        for line in brief.read_text().splitlines():
            if line.startswith("**Winner:**") or line.startswith("**Judge composite:**"):
                parts.append(f"[prior brief {brief.name}] {line.strip()}")
    front = _verticals().get(vertical, {}).get("target_domain", "")
    siblings = [k for k, v in _verticals().items()
                if v.get("target_domain") == front and k != vertical]
    if PUBLISHED_LOG.exists():
        rows = PUBLISHED_LOG.read_text().splitlines()
        for r in rows[-120:]:
            if f"{vertical}|" in r or any(f"{s}" in r for s in siblings):
                parts.append(f"[published] {r.strip()[:220]}")
    return "\n".join(parts[-40:]) or "(no prior-cycle context found)"


def anchors_ok(brief: str, signals_text: str) -> list[str]:
    """Mechanical re-check of the anchor law (§4 note): full https URLs never in backticks,
    two-or-more distinct, no comma joins inside a single paren group, each URL's clean form
    present byte-for-byte in the signals file."""
    problems: list[str] = []
    if "**Angle Type:** Synthesis" not in brief:
        return problems
    if "`https://" in brief:
        problems.append("backtick-wrapped anchor URL — rewrite in plain parentheses")
    for m in re.finditer(r"\((https://[^)\s]+),", brief):
        problems.append(f"comma inside anchor parens — join with ' and ': {m.group(1)}")
    urls = {u.rstrip(".,;") for u in re.findall(r"https://[^\s)>]+", brief)}
    if len(urls) < 2:
        problems.append("synthesis brief needs >= 2 distinct https:// anchor URLs")
    for u in urls:
        if u not in signals_text:
            problems.append(f"anchor not present in signals file: {u}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description="Score signals into an angle brief — one call")
    ap.add_argument("--vertical", required=True)
    ap.add_argument("--signals", default="")
    ap.add_argument("--mode", default="news", choices=("news", "evergreen"))
    ap.add_argument("--day", default=dt.date.today().isoformat())
    ap.add_argument("--model", default=frontier_llm.TEXT_MODEL)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--tag", default="", help="suffix for the output filename (pilot runs)")
    args = ap.parse_args()

    signals_path = (pathlib.Path(args.signals) if args.signals
                    else discover_signals(args.vertical, args.day))
    if not signals_path or not signals_path.exists():
        print(f"no signals file for {args.vertical} on {args.day} — run the radar first")
        return 2
    signals_text = signals_path.read_text()
    if "<!-- synthesis-seed:start -->" not in signals_text:
        print("signals file has no seeded synthesis block — run "
              f"`python3 scripts/synthesize_topics.py --seed {signals_path}` first")
        return 2

    v = _verticals().get(args.vertical, {})
    persona = v.get("target_persona", "reader")
    skill = SKILL.read_text()
    prompt = f"""You are the desk's Virality Judge. You score signal rows and return ONE winning
angle (or "no publish"). The full judging law follows, then this run's inputs.

=== JUDGING LAW (skills/virality_judge.md, read §2 onward) ===
{skill}
=== END LAW ===

=== RUN INPUTS ===
Vertical: {args.vertical} ({v.get('label', '')}) — mode: {args.mode}
Target persona id: {persona}
Date: {args.day}

De-dup context — prior-cycle angle-brief winners for this vertical (30d) and everything
published on the same front in the last 7 days (treat a sibling's event as a retread here):
{dedup_context(args.vertical)}

The signals file with its seeded Candidate Synthesis Pairs block:
{signals_path.name}:
{signals_text}
=== END INPUTS ===

Write the angle brief now, as markdown, in exactly the Format A (synthesis) or Format B
(single-signal) shape from §4 of the law. Rules the build will check mechanically — obey them
or the run is rejected:
- Anchor URLs: full https:// inside plain parentheses, each byte-identical to a URL in the
  signals file, never in backticks, two anchors joined with ` and ` never a comma.
- The `**Scores:**` line must contain the composite, e.g. `E=8, A=9, S=8 → 8.3`.
- A synthesis wins only at ≥ 8.0 AND ≥ 0.3 over the best single-signal candidate (§2.5).
- Carry the §3.5 de-dup verdicts (retread → cap Novelty at 6.0; all-retread → "no publish").
Output ONLY the brief markdown, nothing else. If nothing clears the gate, output a brief
whose Winner line is exactly `**Winner:** no publish` followed by the scoring table."""

    if args.dry_run:
        print(prompt)
        return 0

    print(f"judge: {signals_path.name}  (1 frontier call, {args.model})")
    out = frontier_llm.chat(prompt, model=args.model, max_tokens=16000,
                            temperature=0.4, timeout=args.timeout,
                            thinking=False, stage=f"judge:{args.vertical}")
    out_path = RECON / f"{args.day}_{args.vertical}{('_' + args.tag) if args.tag else ''}_angle_brief.md"
    out_path.write_text(out.strip() + "\n")

    verdict: list[str] = []
    m = re.search(r"(?:Composite\s*=\s*|→\s*)(\d\.\d)", out)
    composite = float(m.group(1)) if m else None
    if "**Winner:** no publish" in out:
        verdict.append("NO PUBLISH — judge returned no qualifying candidate")
    elif composite is None:
        verdict.append("no composite found in the brief — re-score by hand")
    elif composite < 8.0:
        verdict.append(f"HOLD — composite {composite} < 8.0 gate")
    problems = anchors_ok(out, signals_text)
    verdict += [f"ANCHOR: {p}" for p in problems]
    print(f"wrote {out_path}")
    print("\n".join(verdict) if verdict else f"PASS — composite {composite}")
    return 1 if (("HOLD" in "".join(verdict) or "ANCHOR" in "".join(verdict)
                  or "re-score" in "".join(verdict)) and "no publish" not in "".join(verdict)) else 0


if __name__ == "__main__":
    sys.exit(main())
