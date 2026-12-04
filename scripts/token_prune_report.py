#!/usr/bin/env python3
"""Compare post proactive-prune cron fires against the pre-change baseline.

Pilot: compression.proactive_prune_tokens 0 -> 100000 (2026-12-04).
Reads ~/.hermes/cron/usage_audit.jsonl; fires >2M tokens after the change-over
timestamp vs the median in context/token_budget_baseline.json. Prints a short
report; exit 0 always (this is a report, not a gate).
"""
import json, os, statistics, sys

CHANGE_TS = "2026-12-04T00:00:00Z"  # config was flipped 2026-12-04 (before that day's fires)
ROOT = "/root/editorial-factory"
audit = os.path.expanduser("~/.hermes/cron/usage_audit.jsonl")
baseline_path = os.path.join(ROOT, "context", "token_budget_baseline.json")

rows = [json.loads(l) for l in open(audit) if l.strip()]
base = json.load(open(baseline_path))
base_vals = [t for _, _, t in base["fires"]]
base_med = statistics.median(base_vals)

post = [
    (r.get("ts"), r.get("job_id"), r.get("total_tokens") or 0)
    for r in rows
    if (r.get("ts", "") > CHANGE_TS) and (r.get("total_tokens") or 0) > 2_000_000
]
lines = ["Token prune pilot — fires >2M after %s vs pre-change median %.1fM (n=%d)"
         % (CHANGE_TS[:10], base_med / 1e6, len(base_vals))]
if not post:
    lines.append("No qualifying fires yet — not enough data.")
else:
    vals = [t for _, _, t in post]
    med = statistics.median(vals)
    lines.append("post: n=%d median %.1fM (min %.1fM max %.1fM)" % (len(vals), med / 1e6, min(vals) / 1e6, max(vals) / 1e6))
    delta = (med - base_med) / base_med * 100
    lines.append("median change vs baseline: %+.0f%%" % delta)
    # cache-break sanity: a warm prune breaks the prefix once; watch for input-miss spikes
    db = None
    try:
        import sqlite3
        db = sqlite3.connect("file:%s/.hermes/state.db?mode=ro" % os.path.expanduser("~"), uri=True)
        crows = db.execute(
            "select input_tokens, cache_read_tokens from sessions where source='cron' and started_at > strftime('%s','now','-3 days') and input_tokens+cache_read_tokens > 2e6"
        ).fetchall()
        if crows:
            hi_miss = [c for c in crows if (c[0] or 0) > 400_000]
            lines.append("sessions with input-miss >400K: %d of %d (prune cache-breaks are expected to be small)" % (len(hi_miss), len(crows)))
    except Exception as e:  # noqa: BLE001
        lines.append("state.db check skipped: %s" % e)
print("\n".join(lines))
sys.exit(0)
