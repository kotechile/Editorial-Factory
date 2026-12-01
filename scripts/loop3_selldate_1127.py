#!/usr/bin/env python3
"""Per-draft Loop 3 driver (900 s socket rebind) for your-sell-date-was-chosen-in-may
(skills/claude_humanizer.md §7). Pattern: scripts/loop3_break_1127.py.
"""
import sys, pathlib

sys.path.insert(0, "/root/editorial-factory/scripts")
import humanize_loop3 as hl
import humanizer_tools as ht
import frontier_llm

ROOT = pathlib.Path("/root/editorial-factory")
draft = ROOT / "context/drafts/2026-11-27_your-sell-date-was-chosen-in-may_draft.md"
out = ROOT / "context/drafts/2026-11-27_your-sell-date-was-chosen-in-may_final.md"

TIGHTEN = ("\n\nReturn ONLY the rewritten article (frontmatter, marked sections, ## Sources, "
           "## Gate report). No preamble, no commentary, no repeated draft.")


import time


def call_frontier_long(prompt):
    last = None
    for attempt in range(5):
        try:
            return ht.call_frontier(prompt, max_tokens=16000, timeout=900)
        except frontier_llm.FrontierError as exc:
            last = exc
            if "truncated" in str(exc):
                prompt = prompt + TIGHTEN
                continue
            print(f"RETRY {attempt+1} after 120s: {exc}", flush=True)
            time.sleep(120)
    raise last


hl.call_gemini = call_frontier_long
text = draft.read_text()
result = hl.humanize_single_draft(text, out)
print("WROTE", out, "exists=", out.exists())
