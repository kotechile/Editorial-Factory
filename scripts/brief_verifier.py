#!/usr/bin/env python3
"""One-shot Fact Verifier (Loop 2) — replaces the agent turns of skills/fact_check.md.

Input : the day's `_angle_brief.md`.
Output: `context/recon_proposals/YYYY-MM-DD_<vertical>_verified_brief.md`.

Three mechanical moves around two frontier calls:
  1. call — extract the checkable claims as JSON (leg, claim, source URL);
  2. the script itself fetches every source URL with `source_gate.fetch` (the same fetcher the
     push gate uses: browser-UA retry on a bot-wall 404, PDF text, HTML→text) — no agent turns;
  3. call — grade each claim against its fetched text (VERIFIED/FLAGGED/REMOVED) and write the
     verified-brief table + rulings.

    python3 scripts/brief_verifier.py --vertical supply_chain
    python3 scripts/brief_verifier.py --brief context/recon_proposals/<file>_angle_brief.md
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import frontier_llm  # noqa: E402
import source_gate  # noqa: E402
from illustration_creator import parse_json_object  # noqa: E402

SKILL = ROOT / "skills" / "fact_check.md"
RECON = ROOT / "context" / "recon_proposals"
EXCERPT_CHARS = 90000          # per source, into the grading prompt

def _excerpt(text: str) -> str:
    """Head+tail window so mid-document sections survive truncation."""
    if len(text) <= EXCERPT_CHARS:
        return text
    half = EXCERPT_CHARS // 2
    return text[:half] + "\n[... excerpt elided ...]\n" + text[-half:]
MAX_SOURCES = 8


def discover_brief(vertical: str, day: str, tag: str = "") -> pathlib.Path | None:
    hits = sorted(RECON.glob(f"{day}_{vertical}{('_' + tag) if tag else ''}_angle_brief.md"))
    return hits[-1] if hits else None


def extract_claims(brief: str, model: str, timeout: int) -> list[dict]:
    prompt = f"""Below is an angle brief for tomorrow's article. Extract every concrete,
checkable claim it leans on: a number, benchmark, quote, ship date, policy change, funding
figure or named decision. Reject vague claims ("X is transforming Y") — they are not checkable.
For a synthesis brief extract 2–3 load-bearing claims per anchor leg plus any relational claim
bridging the two — EVERY concrete figure the brief leans on ($ amounts, dates, percentages) is a
claim; two claims per leg is the floor because the Dual-Anchor Gate requires 2 VERIFIED per leg.
For each claim give the single best source URL to verify it against (the
brief's own anchor/primary URL, never an aggregator).

Output ONLY a JSON object: {{"claims": [{{"leg": "A|B|bridge", "claim": "<one sentence>",
"url": "https://…"}}, …]}} — 4 to 8 claims.

=== ANGLE BRIEF ===
{brief}
=== END ==="""
    raw = frontier_llm.chat(prompt, model=model, max_tokens=8000, temperature=0.1,
                            timeout=timeout, json_mode=True, thinking=False,
                            stage="verify:extract")
    data = parse_json_object(raw)
    claims = data.get("claims") or []
    seen: set[tuple[str, str]] = set()
    out = []
    for c in claims:
        u = str(c.get("url", "")).strip()
        key = (str(c.get("leg", "?")), str(c.get("claim", ""))[:60])
        if u.startswith("http") and key not in seen:
            seen.add(key)
            out.append({"leg": c.get("leg", "?"), "claim": c.get("claim", ""), "url": u})
    return out[:MAX_SOURCES]


def fetch_all(urls: list[str]) -> dict[str, dict]:
    pages = {}
    for u in urls:
        res = source_gate.fetch(u)
        text = res.get("text", "")
        pages[u] = {"status": res.get("status"), "http": res.get("http", ""),
                    "text": _excerpt(text), "truncated": len(text) > EXCERPT_CHARS}
        print(f"  fetched {u} → {res.get('status')} {res.get('http', '')} "
              f"({len(text)} chars)" + (" TRUNCATED" if pages[u]['truncated'] else ""))
    return pages


def grade(claims: list[dict], pages: dict[str, dict], brief: str,
          model: str, timeout: int) -> str:
    excerpts = "\n\n".join(
        f"--- SOURCE: {u} (status={p['status']} http={p['http']}) ---\n{p['text']}"
        for u, p in pages.items())
    prompt = f"""You are the desk's fact verifier. Grade each claim against the fetched source
text below. Rules from skills/fact_check.md that you must carry into the output:
- Primary = origin (paper, vendor changelog, regulator, filing). A fetch wall (403, 404 on a
  reader-openable page, timeout) is UNVERIFIED-BY-WALL, never evidence the claim is wrong.
- When a source's prose and its own data table disagree, the table is the claim of record —
  write the divergence into the brief.
- Never merge two figures a source keeps separate; never count a list you have not counted.
- Statuses: VERIFIED (matched at a primary source), FLAGGED (partial/conflict — record the
  discrepancy), REMOVED (no retrievable source; delete the claim).

Output ONLY markdown for the verified brief, in this exact shape. The `## Verification
rulings` section MUST start with one status line PER CLAIM, each in EXACTLY this format
(leg letter and number from the CLAIMS TO GRADE list, no exceptions). The claim id you write MUST copy the claim's own
`[leg]` tag from the CLAIMS TO GRADE list verbatim (a claim tagged `[B]` is Claim B<n>,
never Claim A<n>, and the <n> is that leg's running count, not the list position):
`- Claim <leg><n> [<STATUS>] — <what was matched or why not>` (e.g. `- Claim A1 [VERIFIED] — 21.6% distribution-cost increase matched in the CEO quote`)
then one bullet per leg and any FLAGGED/REMOVED discrepancy:

# Verified Brief: <vertical> — <date>

**Angle Type:** <Synthesis|Single-Signal> · **Persona:** <persona> · **Surface:** <domain>
**Decision the reader is facing:** <one sentence from the brief>
**Thesis:** <one sentence from the brief>

| # | Source | URL | Retrieved | Figure | Measured | Class |
|---|---|---|---|---|---|---|
(rows: one per verified figure/quote, `Class` = primary (host) / secondary / forecast — as seen
in the excerpts)

=== ANGLE BRIEF ===
{brief}
=== CLAIMS TO GRADE ===
""" + "\n".join(f"{i+1}. [{c['leg']}] {c['claim']}  →  {c['url']}"
                for i, c in enumerate(claims)) + f"""

=== FETCHED SOURCE TEXT ===
{excerpts}
=== END ===

Vertical/date/persona/domain for the header come from the angle brief itself."""
    return frontier_llm.chat(prompt, model=model, max_tokens=16000, temperature=0.2,
                             timeout=timeout, thinking=False, stage="verify:grade")


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify the angle brief — 2 calls, no agent turns")
    ap.add_argument("--vertical", required=True)
    ap.add_argument("--brief", default="")
    ap.add_argument("--day", default=dt.date.today().isoformat())
    ap.add_argument("--model", default=frontier_llm.TEXT_MODEL)
    ap.add_argument("--tag", default="", help="suffix for the output filename (pilot runs)")
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    brief_path = (pathlib.Path(args.brief) if args.brief
                  else discover_brief(args.vertical, args.day, args.tag))
    if not brief_path or not brief_path.exists():
        print(f"no angle brief for {args.vertical} on {args.day} — run signal_judge.py first")
        return 2
    brief_text = brief_path.read_text()
    print(f"verifier: {brief_path.name}")

    claims = extract_claims(brief_text, args.model, args.timeout)
    if not claims:
        print("no checkable claims extracted — brief is under-sourced")
        return 1
    print(f"claims: {len(claims)} across {len({c['url'] for c in claims})} sources")

    pages = fetch_all(sorted({c["url"] for c in claims}))
    print("grading…")
    out = grade(claims, pages, brief_text, args.model, args.timeout)
    tag_sfx = f"{('_' + args.tag) if args.tag else ''}"
    if args.tag and args.tag in brief_path.name:
        tag_sfx = ""
    out_path = RECON / brief_path.name.replace("_angle_brief.md", f"{tag_sfx}_verified_brief.md")
    out_path.write_text(out.strip() + "\n")

    pairs = re.findall(r"Claim ([A-Za-z0-9]+) \[(VERIFIED[^\]]*|FLAGGED[^\]]*|REMOVED)\]", out)
    if not pairs:
        pairs = re.findall(r"Claim ([A-Za-z0-9]+) \[[A-Z]+\] — ([A-Z][A-Z-]+)", out)
    if not pairs:
        pairs = re.findall(r"Claim ([A-Za-z0-9]+) — ([A-Z][A-Z-]+)", out)
    if not pairs:
        pairs = re.findall(r"Claim \d+ \[[A-Z]+\] —[^:]*:\s*([A-Z][A-Z-]+)", out)
        pairs = [(str(i + 1), s) for i, s in enumerate(pairs)]
    n_verified = sum(1 for _, s in pairs if s.startswith("VERIFIED"))
    n_removed = sum(1 for _, s in pairs if s == "REMOVED")
    legs_verified: dict[str, int] = {}
    for cid, s in pairs:
        if s.startswith("VERIFIED"):
            legs_verified[cid[0].upper()] = legs_verified.get(cid[0].upper(), 0) + 1
    synth = "**Angle Type:** Synthesis" in brief_text
    hard = []
    if synth and len(legs_verified) >= 2 and min(legs_verified.values()) < 2:
        hard.append(f"synthesis brief: a leg has < 2 VERIFIED claims (per-leg: {legs_verified})")
    elif synth and n_verified < 4:
        hard.append(f"synthesis brief: needs >= 2 VERIFIED per leg; total VERIFIED = {n_verified} "
                    "(extraction may be under-collecting — re-run)")
    if n_removed >= 2:
        hard.append(f"{n_removed} REMOVED claims — under-sourced, return to the Judge")
    if not pairs:
        hard.append("no per-claim status lines found in the verified brief — check the output format")
    print(f"wrote {out_path}")
    print("claim statuses:", pairs or "(none parsed)")
    if hard:
        print("\n".join("HOLD — " + h for h in hard))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
