#!/usr/bin/env python3
"""Per-draft Loop 3 driver (900 s socket rebind) for your-90-percent-sits-out-the-break
(skills/claude_humanizer.md §7). Pattern: scripts/loop3_console_1113.py.
"""
import sys, pathlib

sys.path.insert(0, "/root/editorial-factory/scripts")
import humanize_loop3 as hl
import humanizer_tools as ht
import frontier_llm

ROOT = pathlib.Path("/root/editorial-factory")
draft = ROOT / "context/drafts/2026-11-27_your-90-percent-sits-out-the-break_draft.md"
out = ROOT / "context/drafts/2026-11-27_your-90-percent-sits-out-the-break_final.md"

TIGHTEN = ("\n\nReturn ONLY the rewritten article (frontmatter, marked sections, ## Sources, "
           "## Gate report). No preamble, no commentary, no repeated draft.")


def call_frontier_long(prompt):
    try:
        return ht.call_frontier(prompt, max_tokens=32000, timeout=900)
    except frontier_llm.FrontierError as exc:
        if "truncated" not in str(exc):
            raise
        print("RETRY after truncation, tighter prompt", flush=True)
        return ht.call_frontier(prompt + TIGHTEN, max_tokens=32000, timeout=900)


hl.call_gemini = call_frontier_long
text = draft.read_text()
result = hl.humanize_single_draft(text, out)
print("WROTE", out, "exists=", out.exists())
