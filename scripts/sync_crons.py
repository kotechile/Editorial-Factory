#!/usr/bin/env python3
"""Reconcile editorial cron jobs with context/verticals.json (config-as-data).

Run ON THE VPS:  python3 scripts/sync_crons.py            # apply
                 python3 scripts/sync_crons.py --dry-run   # show the plan only
                 python3 scripts/sync_crons.py --check     # exit 1 if drifted (no writes)

Contract: exactly one `Full Pipeline: <vertical>` job per registry entry, on the
cadence the registry declares, running the pipeline sequence the registry
declares. Four ways that can fail, all of them reported:

  missing  — a registry vertical with no job            → create
  drifted  — a job whose schedule != registry cadence   → edit
  stale
  prompt   — a job whose instruction != prompt_for(v)   → edit
             (the registry owns the step sequence, so a step added to the
             template — e.g. the `synthesize_topics.py --seed` step — cannot
             silently fail to reach the live fleet)
  orphan   — a `Full Pipeline:` job for a vertical that is no longer in the
             registry (retired vertical, e.g. home_systems_reno replaced by the
             Home & Lifestyle set)                      → reported; removed only
                                                          with --retire-orphans

The create-only version of this script skipped any job whose name already
existed, so a cadence change in the registry never reached the live job —
`--check` (wired into scripts/verify.sh) is what makes that class of drift loud.

Adding a vertical: append an entry to context/verticals.json with a "cadence",
re-run this script, then `node scripts/vertical-sync.mjs --vendor` in
/root/software-factory-core so the coverage-ledger snapshot matches.

Staggering: every pipeline job fires in a 30-minute slot (10:30-13:00 UTC) and the
registry's slots are unique per weekday — concurrent full pipelines share the
frontier (kie.ai) and deepseek endpoints, and a 6-way 06:00 collision is what we
were seeing before. Keep slots unique per day when adding a vertical.

Off-peak: DeepSeek bills weekday tokens at 2x inside 01:00-04:00 and 06:00-10:00 UTC
(weekends are off-peak all day), and the scheduler reads these hours on the host clock,
which is UTC here. Every weekday cadence therefore sits at/after 10:30 UTC — the first
slot after the 06:00-10:00 window — so a slow pipeline cannot start inside the 2x band.
`plan()`-adjacent `peak_violations()` is what refuses a registry edit that lands in peak;
scripts/check_offpeak_crons.py applies the same rule to the whole live fleet (watchdogs,
one-shots, interval jobs).
"""
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKDIR = REPO  # self-locating: /root/editorial-factory on the VPS
PREFIX = "Full Pipeline: "

# The evergreen fleet is a second schedule, not a second step: one `Evergreen Pipeline: <vertical>`
# job per registry `evergreen_cadence`. A news run and an evergreen run for the same vertical are
# separate jobs because they are separate pipelines with separate gates — the Judge's >=8
# freshness/synthesis gate cannot score a durable topic (Novelty carries 0.40), so folding the
# evergreen pass into the news instruction would dead-end every token on the news gate first.
# The registry owns this instruction text too (see plan()'s stale-prompt class).
EVERGREEN_PREFIX = "Evergreen Pipeline: "

# The review fleet is the third schedule: one `Review Pipeline: <vertical>` job per registry
# `review_cadence`, producing a buying-decision article (quick review or head-to-head comparison).
# It exists because neither other gate can score a product claim — the news gate weights Novelty
# 0.40 and the evergreen gate rewards figures that stay true for a year, while a review's load
# bearing numbers are prices that expire in weeks. Its floor is scripts/review_gate.py.
REVIEW_PREFIX = "Review Pipeline: "

# (registry cadence key, job-name prefix) for every fleet. Both the peak gate and the slot gate
# read this: a cadence the gates cannot see is a cadence that can collide with a live job.
FLEET_CADENCES = (
    ("cadence", PREFIX),
    ("evergreen_cadence", EVERGREEN_PREFIX),
    ("review_cadence", REVIEW_PREFIX),
)

# Live jobs deliver to the Slack home channel (#loop-ai) — that is where the
# @Simon approve gate is read. bot-chat:editor is not wired in this workspace.
DELIVER = os.environ.get("EDITORIAL_CRON_DELIVER", "slack")
# Fleet tier (owner, 2026-11-19): the editorial modules run the CHEAP GLM tier — RADAR,
# VIRALITY JUDGE, FACT-CHECK, FIRST DRAFT and HEADLINE OPTIMIZATION are all decision-shaped
# volume work, so they never touch the frontier. Only FINAL REVIEW & REWRITE and ART DIRECTION
# (scripts/frontier_llm.TEXT_MODEL, i.e. z-ai/glm-5.3 pinned to Decart's fp4 endpoint) are
# frontier calls, and those live inside the scripts rather than in a cron pin.
# Override with EDITORIAL_CRON_MODEL / EDITORIAL_CRON_PROVIDER.
MODEL = os.environ.get("EDITORIAL_CRON_MODEL", "z-ai/glm-5.3-flash")
PROVIDER = os.environ.get("EDITORIAL_CRON_PROVIDER", "openrouter")
JOBS_PATH = os.environ.get(
    "EDITORIAL_CRON_JOBS", os.path.expanduser("~/.hermes/cron/jobs.json")
)

CHECK = "--check" in sys.argv
DRY_RUN = "--dry-run" in sys.argv or CHECK
RETIRE_ORPHANS = "--retire-orphans" in sys.argv

# DeepSeek peak windows, [start_hour, end_hour) Mon-Fri, in UTC (the host clock the scheduler
# reads cadences in). Peak tokens cost 2x. Mirrored by scripts/check_offpeak_crons.py, which
# audits the non-registry jobs too; this copy is what stops a registry edit from *creating*
# a peak-scheduled pipeline.
PEAK_WINDOWS_UTC = ((1, 4), (6, 10))
PEAK_DAYS = (1, 2, 3, 4, 5)


def in_peak_hour(hour):
    return any(lo <= hour < hi for lo, hi in PEAK_WINDOWS_UTC)


def expand_cron_field(field, lo, hi):
    """The set of values a cron field covers, or None when it cannot be read.

    Handles '*', plain values, ranges ('a-b'), steps ('*/n', 'a-b/n') and comma lists. A field
    that cannot be read returns None, and the caller must treat None as *unproven*, never as
    off-peak — that is the property that keeps the gate un-satisfiable by accident.
    """
    out = set()
    for part in str(field or "").split(","):
        part = part.strip()
        if not part:
            return None
        base, _, step_txt = part.partition("/")
        if step_txt:
            try:
                step = int(step_txt)
            except ValueError:
                return None
            if step <= 0:
                return None
        else:
            step = 1
        if base == "*":
            start, end = lo, hi
        elif "-" in base.lstrip("-"):
            a, _, b = base.partition("-")
            try:
                start, end = int(a), int(b)
            except ValueError:
                return None
        else:
            try:
                start = end = int(base)
            except ValueError:
                return None
        if start > end or start < lo or end > hi:
            return None
        out.update(range(start, end + 1, step))
    return out or None


def cadence_verdict(cadence):
    """('ok'|'peak'|'unknown', message) for a 5-field cron cadence, weekday fires only.

    An hour expression is *expanded* rather than assumed: a range such as '11-23' or a step such
    as '*/2' is read value by value, so a cadence that genuinely clears both windows ('11-23' does)
    is no longer reported as a violation. Anything unreadable stays unproven and is reported.
    """
    parts = (cadence or "").strip().split()
    if len(parts) != 5:
        return "unknown", f"not a 5-field cron expression: {cadence!r}"
    minute, hour, dom, month, dow = parts
    dows = expand_cron_field(dow, 0, 7)
    if dows is None:
        return "unknown", f"unreadable day-of-week field: {dow!r}"
    dows = {d % 7 for d in dows}
    weekdays = [d for d in dows if d in PEAK_DAYS]
    if not weekdays:
        return "ok", "weekend only — weekends are off-peak all day"
    hours = expand_cron_field(hour, 0, 23)
    if hours is None:
        return "peak", (f"cadence '{cadence}' has an unreadable hour field — it cannot be proven "
                        f"off-peak against the DeepSeek peak windows "
                        f"(Mon-Fri 01:00-04:00 / 06:00-10:00 UTC, 2x tokens)")
    if any(in_peak_hour(h) for h in hours):
        return "peak", (f"cadence '{cadence}' fires inside a DeepSeek peak window "
                        f"(Mon-Fri 01:00-04:00 / 06:00-10:00 UTC, 2x tokens)")
    return "ok", "weekday fires are outside the peak windows"


def peak_violations(verticals):
    """Every registry cadence (all fleets) that fires inside a DeepSeek peak window."""
    out, seen = [], set()
    for v in verticals:
        for key, _prefix in FLEET_CADENCES:
            cadence = v.get(key)
            if not cadence:
                continue
            verdict, msg = cadence_verdict(cadence)
            if verdict in ("peak", "unknown") and (v["id"], cadence) not in seen:
                seen.add((v["id"], cadence))
                out.append((v, cadence, msg))
    return out


def load_verticals():
    with open(os.path.join(REPO, "context", "verticals.json")) as f:
        return json.load(f).get("verticals", [])


def read_live(prefix=PREFIX):
    """Read the scheduler's persistent store, for one fleet. Absent store = not the cron host."""
    if not os.path.exists(JOBS_PATH):
        return None
    with open(JOBS_PATH) as f:
        raw = json.load(f)
    jobs = raw["jobs"] if isinstance(raw, dict) else raw
    out = []
    for j in jobs:
        name = j.get("name") or ""
        if not name.startswith(prefix):
            continue
        sched = j.get("schedule") or {}
        out.append(
            {
                "id": j.get("id"),
                "name": name,
                "vertical": name[len(prefix):],
                "cadence": sched.get("expr") or sched.get("display") or "",
                "enabled": bool(j.get("enabled", True)),
                "prompt": j.get("prompt") or "",
            }
        )
    return out


def gate_step(vid, mode):
    """The first instruction of every run: ask the owner switches before spending a token.

    The switches live in Supabase (`factory_config.generation_control`, toggled from PressFlow) and
    `scripts/generation_gate.py` exits 3 when this loop is off. The cron job itself only disappears
    on the next `sync_crons.py`, which runs on the host — so without this step a paused vertical
    would keep researching and drafting until someone remembered to sync. The gate is what makes
    the dashboard switch bite on the very next tick.
    """
    return (
        f"STEP 0 — GATE (before any research, fetch or draft): run `python3 scripts/generation_gate.py "
        f"--mode {mode} --vertical {vid}`. If it exits 3 the owner has switched this loop off — reply "
        f"with its one-line verdict and STOP: no radar, no brief, no draft, no publish. "
    )


def token_budget_step():
    """Efficiency law appended to every fleet prompt (owner, 2026-12-01).

    Median cron fire burns ~8.8M tokens because every tool result is re-sent on every later
    call, so large reads compound quadratically. This block is the fix: shrink reads, prefer
    script calls, and fail loud instead of grinding.
    """
    return (
        "TOKEN BUDGET — this run is metered; every tool result is re-sent on every later call, "
        "so a big read is paid dozens of times. Rules: "
        "(1) Never dump a whole file, sitemap, log or web page into context — read a file in "
        "slices of at most 80 lines, grep for the line you need, and when a fetch returns more "
        "than ~3,000 characters, write the digest to disk and keep only that in context. "
        "(2) Prefer ONE script call over several agent turns: run_pipeline.py start | gate-brief | "
        "review | gate | publish | finish, synthesize_topics --seed, evergreen_gate --brief, "
        "host_probe --check — their stdout is the record; do not re-print or re-read it. "
        "(3) Do not re-read a skill or a gate's source mid-run, and never cat the article back "
        "after writing it — the gate is the check. "
        "(4) HARD STOP: if the same step has failed twice, or you have passed ~45 tool calls, "
        "write a <=900-character failure row to context/content_calendar.md (detail to "
        "context/run_log/YYYY-MM-DD_<slug>.md) naming the failing gate, and end the run. "
        "A short, loud failure beats a long, silent grind. "
    )


def prompt_for(v):
    vid = v["id"]
    label = v.get("label", vid)
    return gate_step(vid, "news") + (
        f"Run the full editorial pipeline for vertical '{vid}' ({label}) per the "
        f"skills in {WORKDIR}/skills/ (radar_30day -> synthesize_topics --seed -> "
        f"virality_judge -> fact_check -> story_draft -> claude_humanizer). "
        f"After the Radar writes context/recon_proposals/YYYY-MM-DD_{vid}_signals.md, run "
        f"`python3 scripts/synthesize_topics.py --seed context/recon_proposals/YYYY-MM-DD_{vid}_signals.md` "
        f"to seed that file's Candidate Synthesis Pairs block (mechanical and advisory: it never scores "
        f"the >=8 gate, and \"no valid pair\" is a legitimate result — re-run it if you add or remove a "
        f"signal row, or scripts/verify.sh §8 will read the block as stale). Then pass the seeded file to "
        f"the Judge. Run the mechanical steps through `python3 scripts/run_pipeline.py` "
        f"(start | seed | gate-brief | review | gate | publish | finish): `start` prints the persona, "
        f"the angles, the titles you must not repeat and the artifact paths, and `gate` runs the whole "
        f"push-blocking battery and prints failures only — do not re-read the gate sources or run each "
        f"checker by hand. When the article clears verification and the frontier rewrite, PERSIST it in the "
        f"same run — `python3 scripts/publish.py context/drafts/<slug>_final.md` writes published/, the "
        f"published log, Supabase and the sitemap, then write the run-log row into "
        f"context/content_calendar.md as a cell of at most 900 characters (the full derivation belongs in "
        f"context/run_log/YYYY-MM-DD_<slug>.md). Persistence to the reader site (giniloh.com / wellroost.com, "
        f"via the CMS) + Supabase is NOT approval-gated, and the CMS draft push is part of the same "
        f"pass. The draft must carry `kind: news` in its frontmatter — the push tags the CMS post "
        f"with it, so a news piece is filterable as news rather than mistaken for a durable one. "
        f"There is no social distribution step: the LinkedIn and Reddit channels were removed "
        f"by the owner on 2026-10-06, so write no LinkedIn/Reddit copy and queue nothing. Record a "
        f"lesson with `python3 scripts/learn.py` (kind host|pitfall) — never append to a SKILL.md, which "
        f"every future run re-reads; and probe an unknown host with `python3 scripts/host_probe.py "
        f"--check <url>` before spending a fetch on it. Write "
        f"artifacts to context/recon_proposals/ and context/drafts. " + token_budget_step()
    )


def evergreen_prompt_for(v):
    """The evergreen run's instruction. Same shape as prompt_for(), different pipeline.

    The two fleets deliberately do not share a template: the news instruction's gate is a 30-day
    freshness gate, and reusing it here would let a model 'clear' an evergreen brief by scoring it
    as news (or dead-end every durable topic on Novelty, which carries 0.40).
    """
    vid = v["id"]
    label = v.get("label", vid)
    return gate_step(vid, "evergreen") + (
        f"Run the EVERGREEN pipeline for vertical '{vid}' ({label}) per "
        f"{WORKDIR}/skills/evergreen_topics.md (evergreen_topics -> evergreen_gate --brief -> "
        f"fact_check -> story_draft -> claude_humanizer). This is NOT a news sweep: the topic does "
        f"not have to be new, it has to be USEFUL to the persona and stay true for months — so the "
        f"30-day window and the virality Judge DO NOT run here, and a topic whose value expires "
        f"inside 90 days belongs in the news pipeline instead. Pick the topic from the evidence "
        f"sources that skill lists (the vertical's own primary_angles, the persona's wants in "
        f"context/personas.json, context/growth_os/founder-voice.md and customer-truth.md, the "
        f"intel feeds, and GSC striking-distance queries when impressions are meaningful) — never "
        f"from a topic you invented. Write the brief to "
        f"context/recon_proposals/YYYY-MM-DD_{vid}_evergreen_brief.md, then run "
        f"`python3 scripts/evergreen_gate.py --brief context/recon_proposals/"
        f"YYYY-MM-DD_{vid}_evergreen_brief.md` — the gate fetches every cited primary source and "
        f"needs >= 3 distinct https sources that actually contain the figure cited, plus a named "
        f"persona decision and a de-dup check against the last 180 days of this vertical's briefs "
        f"and published articles; it writes the `<!-- evergreen-gate: -->` marker that "
        f"scripts/verify.sh reads (re-run it if you add or remove a source row, or the marker reads "
        f"as stale). A run where no candidate clears the gate returns \"no publish\" and says why — "
        f"that is a legitimate outcome, never pad it with an unsourced or throwaway topic. Only then "
        f"does the brief go to fact_check -> story_draft -> claude_humanizer. Run the mechanical steps "
        f"through `python3 scripts/run_pipeline.py` (start | gate-brief | review | gate | publish | "
        f"finish): `start` prints the persona, the angles and the titles you must not repeat, "
        f"`gate-brief` runs the gate, and `gate` runs the whole push-blocking battery and prints failures "
        f"only — do not re-read the gate sources or run each checker by hand. When the article "
        f"clears verification and the frontier rewrite, PERSIST it in the same run — `python3 "
        f"scripts/publish.py context/drafts/<slug>_final.md` writes published/, the published log, "
        f"Supabase and the sitemap, then write the run-log row into context/content_calendar.md as a cell "
        f"of at most 900 characters (detail to context/run_log/YYYY-MM-DD_<slug>.md). "
        f"Persistence to the reader site + Supabase is NOT approval-gated, and there is no social "
        f"distribution step (the LinkedIn and Reddit channels were removed by the owner on "
        f"2026-10-06). The draft must carry `kind: evergreen`, `archetype: evergreen` and "
        f"`evergreen: true` in its frontmatter — `kind` is the tag the push puts on the CMS post. "
        f"Record a lesson with `python3 scripts/learn.py` (kind host|pitfall) — never append to a "
        f"SKILL.md, which every future run re-reads; probe an unknown host with "
        f"`python3 scripts/host_probe.py --check <url>` before spending a fetch on it. "
        f"Write artifacts to context/recon_proposals/ and context/drafts. " + token_budget_step()
    )


def review_prompt_for(v):
    """The review run's instruction: a buying decision, gated on sourced prices.

    Deliberately a third template. The news gate would dead-end a product review on freshness, and
    the evergreen gate rewards figures that stay true for a year while a review's load-bearing
    numbers are prices that expire in weeks. The floor here is scripts/review_gate.py: every price
    must appear on the page cited, prices must be dated, and no hands-on claim is admissible
    because this pipeline has no hardware.
    """
    vid = v["id"]
    label = v.get("label", vid)
    return gate_step(vid, "review") + (
        f"Run the REVIEW pipeline for vertical '{vid}' ({label}) per "
        f"{WORKDIR}/skills/review_comparison.md (review brief -> review_gate --brief -> fact_check -> "
        f"story_draft -> claude_humanizer). This is neither the news sweep nor the evergreen track: "
        f"the subject does not have to be new and does not have to stay true for a year, it has to "
        f"settle a PURCHASE the persona is facing this season, in one of two formats — "
        f"`quick_review` (one primary product, ~700-900 words) or `comparison` (2-4 products, never "
        f"more, ~900-1200 words). Choose the products from the evidence the skill lists (the "
        f"vertical's primary_angles, the intel feeds' product_evaluations, retailer/manufacturer "
        f"price pages, owner reports, GSC review/vs queries) — never from a product you invented and "
        f"never with a price you did not fetch. Write the brief to "
        f"context/recon_proposals/YYYY-MM-DD_{vid}_review_brief.md, then run "
        f"`python3 scripts/review_gate.py --brief context/recon_proposals/"
        f"YYYY-MM-DD_{vid}_review_brief.md` — the gate fetches every cited source, requires each "
        f"listed price to appear on the page cited, >= 3 verified figures on >= 2 hosts, a "
        f"`Price as of` date inside 60 days, a verdict that names a product, and NO hands-on claim "
        f"('we tested' fails: this pipeline does not handle hardware — say what the specs and owner "
        f"reports show, and say that the unit was not handled). It writes the `<!-- review-gate: -->` "
        f"marker that scripts/verify.sh reads — re-run it after changing a row. A run where no "
        f"product set clears the gate returns \"no publish\" and says why; that is a legitimate "
        f"outcome, never pad it with an unsourced price. Only then does the brief go to fact_check -> "
        f"story_draft -> claude_humanizer, carrying `kind: review`, `archetype: review` and "
        f"`format: quick_review|comparison` in the frontmatter, the mandatory 'what we did not test' "
        f"paragraph, and no Review/AggregateRating schema (we cannot rate hardware we did not test). "
        f"Link the vertical's calculator in the verdict block. Run the mechanical steps through "
        f"`python3 scripts/run_pipeline.py` (start | gate-brief | review | gate | publish | finish): "
        f"`gate-brief` runs the review gate and `gate` runs the whole push-blocking battery, printing "
        f"failures only. When the article clears verification "
        f"and the frontier rewrite, PERSIST it in the same run — `python3 "
        f"scripts/publish.py context/drafts/<slug>_final.md` writes published/, the published log, "
        f"Supabase and the sitemap, then write the run-log row into context/content_calendar.md as a cell "
        f"of at most 900 characters (detail to context/run_log/YYYY-MM-DD_<slug>.md). "
        f"Persistence to the reader site + Supabase is NOT approval-gated, and there is no social "
        f"distribution step (LinkedIn and Reddit were removed on 2026-10-06). Record a lesson with "
        f"`python3 scripts/learn.py` — never append to a SKILL.md — and probe an unknown host with "
        f"`python3 scripts/host_probe.py --check <url>` before spending a fetch on it. Write artifacts to "
        f"context/recon_proposals/ and context/drafts. " + token_budget_step()
    )


def cadence_slots(cadence):
    """[(dow, hour, minute)] for a 5-field cron cadence. [] when it is not a fixed weekly hour
    (expressions like `*/6` or a day/month restriction), which the collision gate cannot judge."""
    parts = (cadence or "").strip().split()
    if len(parts) != 5:
        return []
    minute, hour, dom, month, dow = parts
    if not (minute.isdigit() and hour.isdigit()):
        return []
    if dom != "*" or month != "*":
        return []
    if dow == "*":
        days = list(range(7))
    else:
        try:
            days = [int(d) % 7 for d in dow.split(",")]
        except ValueError:
            return []
    return [(d, int(hour), int(minute)) for d in days]


def slot_collisions(verticals):
    """(slot, first claimant, second claimant) for every (weekday, hour, minute) two registry
    cadences share, across BOTH fleets.

    Slots are 30 minutes apart and unique per weekday because concurrent pipelines stampede the
    shared DeepSeek endpoint and the pinned frontier stylist (a 6-way 06:00 collision is what the
    staggering was introduced for). Until now that invariant was a manual discipline — the table was
    'verified from the live store, not by eye'. The evergreen fleet doubled the number of slots to
    check, so it is a gate.
    """
    seen, clashes = {}, []
    for v in verticals:
        for key, prefix in FLEET_CADENCES:
            cadence = v.get(key)
            for dow, hour, minute in cadence_slots(cadence or ""):
                slot = (dow, hour, minute)
                who = f"{prefix}{v['id']}"
                if slot in seen:
                    clashes.append((slot, seen[slot], who))
                else:
                    seen[slot] = who
    return clashes


def plan(verticals, live, prefix=PREFIX, cadence_key="cadence", enabled_key="news_enabled",
         prompt_fn=None):
    """Drift classes for ONE fleet (the news fleet unless told otherwise).

    Returns (missing, drifted, orphans, paused, stale_prompt, disabled):
      disabled — the registry says this mode is OFF for the vertical but a live job still exists.
                 The registry owns the job's *existence*, so `news_enabled: false` /
                 `evergreen_enabled: false` is a real setting: apply removes the job (and
                 `--check` fails until it is removed). Re-enabling recreates it — one sync run.
                 Reusing pause() here would be ambiguous with an operator's deliberate pause,
                 which this tool must leave alone (`paused`).
    """
    prompt_fn = prompt_fn or prompt_for
    by_vertical = {j["vertical"]: j for j in live}
    registry_ids = {v["id"] for v in verticals}
    missing, drifted, orphans, paused, stale_prompt, disabled = [], [], [], [], [], []
    # An absent `evergreen_cadence` means "this vertical has no evergreen run", not "the fleet is
    # missing a job" — only the news cadence is mandatory per registry entry.
    cadence_optional = prefix != PREFIX
    for v in verticals:
        cadence = v.get(cadence_key)
        j = by_vertical.get(v["id"])
        if not v.get(enabled_key, True):
            if j is not None:
                disabled.append((v, j))
            continue
        if not cadence:
            if cadence_optional:
                continue
            missing.append((v, None, f"missing '{cadence_key}' in registry"))
            continue
        if j is None:
            missing.append((v, cadence, None))
            continue
        if j["cadence"] != cadence:
            drifted.append((v, cadence, j))
        # Prompt drift: the registry owns the instruction text too. Without this class the
        # pipeline sequence a job actually runs can silently diverge from the SOPs (a step
        # added to the registry template never reaches the live fleet — the same failure the
        # create-only sync had with cadences).
        if j.get("prompt") != prompt_fn(v):
            stale_prompt.append((v, j))
        if not j["enabled"]:
            paused.append((v, j))
    orphans = [j for j in live if j["vertical"] not in registry_ids]
    return missing, drifted, orphans, paused, stale_prompt, disabled


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


# (prefix, cadence_key, enabled_key, prompt_fn, label) — the registry carries BOTH fleets, so both
# are reconciled from it. A hand-made evergreen job is invisible to `--check` in exactly the way a
# hand-made pipeline job was, so the same rule applies: never hand-create one.
FLEETS = (
    (PREFIX, "cadence", "news_enabled", prompt_for, "news"),
    (EVERGREEN_PREFIX, "evergreen_cadence", "evergreen_enabled", evergreen_prompt_for, "evergreen"),
    (REVIEW_PREFIX, "review_cadence", "review_enabled", review_prompt_for, "review"),
)


def fleet_states(verticals):
    """[(prefix, cadence_key, enabled_key, prompt_fn, label, live, classes)] for every fleet."""
    out = []
    for prefix, cadence_key, enabled_key, prompt_fn, label in FLEETS:
        live = read_live(prefix)
        classes = plan(verticals, live, prefix=prefix, cadence_key=cadence_key,
                       enabled_key=enabled_key, prompt_fn=prompt_fn)
        out.append((prefix, cadence_key, enabled_key, prompt_fn, label, live, classes))
    return out


def report_states(states):
    for prefix, _ck, _ek, _pf, label, live, classes in states:
        missing, drifted, orphans, paused, stale_prompt, disabled = classes
        print(f"  [{label} fleet] {len(live)} live job(s)")
        for v, cadence, err in missing:
            print(f"    MISSING       {prefix}{v['id']}  ({err or cadence})")
        for v, cadence, j in drifted:
            print(f"    DRIFTED       {prefix}{v['id']}  live='{j['cadence']}' registry='{cadence}'")
        for v, j in stale_prompt:
            print(f"    STALE PROMPT  {prefix}{v['id']}  (live instruction != registry instruction)")
        for v, j in disabled:
            print(f"    DISABLED      {prefix}{v['id']}  ({label}_enabled is false in the registry; "
                  f"job still live — apply removes it)")
        for j in orphans:
            print(f"    ORPHAN        {j['name']}  ({j['cadence']}, not in registry)")
        for v, j in paused:
            print(f"    PAUSED        {j['name']}  (paused by operator; left alone)")


def main():
    verticals = load_verticals()
    if read_live() is None:
        print(f"SKIP: no cron store at {JOBS_PATH} — not the scheduler host.")
        return 0

    states = fleet_states(verticals)
    peaks = peak_violations(verticals)
    clashes = slot_collisions(verticals)
    total_live = sum(len(s[5]) for s in states)
    print(f"registry: {len(verticals)} verticals | live pipeline jobs: {total_live}")
    report_states(states)
    for v, cadence, _msg in peaks:
        print(f"    PEAK          {v['id']}  {cadence} — DeepSeek 2x window "
              f"(Mon-Fri 01:00-04:00 / 06:00-10:00 UTC); move it to at/after 10:30 UTC")
    for slot, first, second in clashes:
        dow, hour, minute = slot
        print(f"    COLLISION     {first} and {second} both fire {hour:02d}:{minute:02d} "
              f"on weekday {dow} — concurrent pipelines stampede the shared endpoints")

    drifted_classes = [c for s in states for c in s[6] if c]
    drift = bool(drifted_classes or peaks or clashes)
    if CHECK:
        print("check: " + ("DRIFT" if drift else
                           f"ok — {len(verticals)} verticals in sync across {len(FLEETS)} fleets "
                           f"(cadence + prompt + enabled + off-peak + slots)"))
        return 1 if drift else 0
    if peaks or clashes:
        # Fail closed: never reconcile the fleet ONTO a 2x-token schedule or a shared slot.
        print(f"refusing to apply: {len(peaks)} peak cadence(s), {len(clashes)} slot collision(s)")
        return 1
    if DRY_RUN:
        print("dry-run: no changes written" if drift else "dry-run: nothing to do")
        return 0

    created = updated = removed = failed = 0
    for prefix, _ck, _ek, prompt_fn, label, _live, classes in states:
        missing, drifted, orphans, paused, stale_prompt, disabled = classes
        for v, cadence, _err in missing:
            if not cadence:
                continue
            r = run(
                ["hermes", "cron", "create", cadence, prompt_fn(v),
                 "--name", prefix + v["id"], "--deliver", DELIVER,
                 "--workdir", WORKDIR, "--model", MODEL, "--provider", PROVIDER]
            )
            if r.returncode == 0:
                print(f"created: {prefix}{v['id']}  ({cadence})")
                created += 1
            else:
                print(f"FAILED: {prefix}{v['id']}  {r.stderr.strip()[:200]}")
                failed += 1
        for v, cadence, j in drifted:
            r = run(["hermes", "cron", "edit", j["id"], "--schedule", cadence])
            if r.returncode == 0:
                print(f"updated: {prefix}{v['id']}  {j['cadence']} -> {cadence}")
                updated += 1
            else:
                print(f"FAILED: edit {prefix}{v['id']}  {r.stderr.strip()[:200]}")
                failed += 1
        for v, j in stale_prompt:
            r = run(["hermes", "cron", "edit", j["id"], "--prompt", prompt_fn(v)])
            if r.returncode == 0:
                print(f"updated prompt: {prefix}{v['id']}")
                updated += 1
            else:
                print(f"FAILED: prompt {prefix}{v['id']}  {r.stderr.strip()[:200]}")
                failed += 1
        for v, j in disabled:
            r = run(["hermes", "cron", "remove", j["id"]])
            if r.returncode == 0:
                print(f"removed ({label}_enabled false): {prefix}{v['id']}")
                removed += 1
            else:
                print(f"FAILED: remove {prefix}{v['id']}  {r.stderr.strip()[:200]}")
                failed += 1
        for j in orphans:
            if not RETIRE_ORPHANS:
                print(f"orphan left in place: {j['name']} (re-run with --retire-orphans)")
                continue
            r = run(["hermes", "cron", "remove", j["id"]])
            if r.returncode == 0:
                print(f"retired orphan: {j['name']}")
                removed += 1
            else:
                print(f"FAILED: remove {j['name']}  {r.stderr.strip()[:200]}")
                failed += 1

    # Verify by re-reading the store — never claim a state we did not observe.
    after = fleet_states(verticals)
    residual = [c for s in after for c in s[6] if c]
    per_fleet = ", ".join(f"{s[4]} {len(s[5])}/{sum(1 for v in verticals if v.get(s[1]) and v.get(s[2], True))}"
                          for s in after)
    print(
        f"done: {created} created, {updated} updated, {removed} removed, {failed} failed | "
        f"verify: {per_fleet} jobs | "
        f"{len(residual)} residual drift, {len(peak_violations(verticals))} peak, "
        f"{len(slot_collisions(verticals))} collision"
    )
    return 1 if (failed or residual or peak_violations(verticals) or slot_collisions(verticals)) else 0


if __name__ == "__main__":
    sys.exit(main())
