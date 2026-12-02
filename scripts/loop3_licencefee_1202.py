import pathlib, sys
sys.path.insert(0, "/root/editorial-factory/scripts")
import humanize_loop3 as hl
import frontier_llm as fl

ROOT = pathlib.Path("/root/editorial-factory")
draft = ROOT / "context/drafts/2026-12-02_licence-you-skip-bills-in-hours_draft.md"
out = ROOT / "context/drafts/2026-12-02_licence-you-skip-bills-in-hours_final.md"

def call_frontier_long(prompt):
    return fl.chat(prompt, max_tokens=16000, temperature=0.7, timeout=900, thinking=False)

hl.call_gemini = call_frontier_long
result = hl.humanize_single_draft(draft.read_text(), out)
print("WROTE", out, "exists=", out.exists())
