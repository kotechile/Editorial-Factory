#!/usr/bin/env bash
# Staged one-shot editorial pipeline — the pilot replacement for the single long agent session.
#
# Old shape : one cron agent session runs radar -> judge -> verify -> draft -> review -> publish,
#             and every stage's turn re-reads the ~160k-token session prefix (~75-95 calls/run).
# New shape : every thinking stage is a one-shot script with a small, fresh prompt; the article
#             state moves between stages as FILES, never as conversation history. The radar stays
#             an agent (exploration is its job) but in its own short session.
#
# Usage:
#   scripts/auto_pipeline.sh <vertical> [--mode news|evergreen] [--skip-radar] [--no-publish]
#
# Stages (each exits non-zero on a HOLD verdict, stopping the run):
#   0 generation_gate.py      the owner's on/off switch (unchanged)
#   1 radar                   agent one-shot (only stage with browser access) — skipped with
#                             --skip-radar if today's _signals.md already exists
#   2 synthesize_topics.py    mechanical seed (unchanged)
#   3 signal_judge.py         ONE frontier call -> _angle_brief.md
#   4 brief_verifier.py       TWO calls + deterministic fetches -> _verified_brief.md
#   5 story_drafter.py        ONE call + the two pre-tune gates -> <slug>_draft.md
#   6 run_pipeline.py review ONE call (article_reviewer) -> _final.md
#   7 run_pipeline.py gate    deterministic gate battery (unchanged)
#   8 publish.py              persistence (omitted with --no-publish)
set -euo pipefail
cd "$(dirname "$0")/.."

VERTICAL="${1:?vertical required}"; shift || true
MODE="news"; SKIP_RADAR=0; NO_PUBLISH=0; TAG=""
while [ $# -gt 0 ]; do
  case "$1" in
    --mode) MODE="$2"; shift 2;;
    --skip-radar) SKIP_RADAR=1; shift;;
    --no-publish) NO_PUBLISH=1; shift;;
    --tag) TAG="$2"; shift 2;;
    *) echo "unknown flag $1"; exit 2;;
  esac
done
DAY=$(date +%F)
TAGARG=${TAG:+--tag "$TAG"}
echo "== auto_pipeline: $VERTICAL mode=$MODE day=$DAY =="
TAGVAR=${TAG:+--tag $TAG}
STAGE=1

# 0 — the owner's gate. Exit 3 = loop switched off.
python3 scripts/generation_gate.py --mode "$MODE" --vertical "$VERTICAL" || exit $?

# 1 — radar (agent one-shot, own session). Skipped when today's signals already exist.
SIGNALS="context/recon_proposals/${DAY}_${VERTICAL}_signals.md"
if [ -f "$SIGNALS" ]; then SKIP_RADAR=1; fi
if [ "$SKIP_RADAR" != "1" ]; then
  LABEL=$(python3 -c "import json;print([v['label'] for v in json.load(open('context/verticals.json'))['verticals'] if v['id']=='$VERTICAL'][0])")
  STAGE=2
  hermes -p radar-editor chat -q "Run the 30-day radar for vertical '$VERTICAL' ($LABEL) per skills/radar_30day.md. Do ONLY the radar: write context/recon_proposals/${DAY}_${VERTICAL}_signals.md in the standard table format, then stop. Do not judge, verify, draft or publish."
fi
[ -f "$SIGNALS" ] || { echo "no signals file — radar failed"; exit 1; }

# 2 — mechanical seed (idempotent)
python3 scripts/synthesize_topics.py --seed "$SIGNALS" || true
STAGE=3

# 3 — the Judge: one call
python3 scripts/signal_judge.py --vertical "$VERTICAL" --mode "$MODE" $TAGVAR

# 4 — the Verifier: two calls + deterministic fetches
python3 scripts/brief_verifier.py --vertical "$VERTICAL" $TAGVAR

# 5 — the Drafter: one call + pre-tune gates
python3 scripts/story_drafter.py --vertical "$VERTICAL" $TAGVAR
DRAFT=$(ls -t context/drafts/${DAY}_*${TAG:+$TAG}*_draft.md | head -1)
echo "draft: $DRAFT"

# 6 — the frontier rewrite (article_reviewer) — already one-shot
python3 scripts/run_pipeline.py review --vertical "$VERTICAL" --draft "$DRAFT" ${TAG:+--out "context/drafts/${DAY}_$(basename "$DRAFT" _draft.md)${TAG}_final.md"} || exit $?

# 7 — the gate battery
FINAL=${DRAFT%_draft.md}_final.md
[ -n "$TAG" ] && FINAL=$(ls -t context/drafts/${DAY}_*${TAG}*_final.md 2>/dev/null | head -1)
python3 scripts/run_pipeline.py gate --file "$FINAL" || exit $?

# 8 — persist
if [ "$NO_PUBLISH" != "1" ]; then
  python3 scripts/publish.py "$FINAL"
fi
echo "== auto_pipeline done: $FINAL =="
