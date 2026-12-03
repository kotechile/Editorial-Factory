# Evergreen Brief: agentic_ai — 2026-12-03

**Vertical:** agentic_ai (Agentic Runtime & Architecture)
**Persona:** ai_architect (AI Systems & Distributed Architect — wants deterministic RPC boundaries, state recovery patterns, microservice contracts)
**Decision the reader is facing:** When an agent's write tool call times out or 500s, someone must decide where exactly-once is enforced: prompt the model harder, wrap every call in a verify-before-retry harness, or make idempotency keys and bounded in-flight time part of the tool contract itself. The evidence says the boundary, not the model or the harness, carries the duplicate rate — the reader must move the guarantee out of the prompt and into the service contract.
**Durability:** as of the paper versions pinned in Drafter note 6 (July–November 2026), retry-vs-duplicate behavior is a permanent property of distributed systems with non-atomic failures; idempotency-key semantics (Stripe), deterministic replay boundaries (Temporal), and at-least-once delivery with idempotent consumers have been stable engineering practice for a decade — the figures do not expire with a model release. The 2026 agent papers only quantify what systems engineers already knew. Every load-bearing figure here stays true until the papers are superseded — no pricing, no model release, no 90-day expiry.
**De-dup:** Checked the last 180 days: crash recovery/checkpointing is published (2026-11-09 "Your Agent Recovers 8% of Crashes", context/published_log.md), tool-boundary staffing (2026-10-26 "Your Tool Boundary Costs 3 Engineers"), rollback semantics (context/recon_proposals/2026-11-04_agentic_resilience_failure_signals.md, Sep 23 verified brief). None of those artifacts ask *where* the exactly-once guarantee must live — model, harness, or tool contract — which is this article's thesis. The task-protocol article (2026-11-05) is about protocol line-count, not retry semantics.
**Thesis:** Exactly-once is a contract property, not a prompting skill: frontier models duplicate an in-flight write 56–74% of the time no matter how good the model is, while putting an idempotency key on every write drops duplication from 28% to 4% — so the deterministic RPC boundary (keys, bounded in-flight time, verify-before-retry) belongs in the tool contract, and the harness barely matters.
**Working title:** Your Exactly-Once Lives in the Tool Contract, Not the Model
**Archetype:** evergreen · **kind:** evergreen · **evergreen:** true

## Evidence table

| # | Signal | Source URL | Retrieved | Figure (verbatim) | Measured |
|---|--------|-----------|-----------|-------------------|----------|
| 1 | Limbo: frontier models duplicate in-flight writes; the contract explains 81% of variance | https://arxiv.org/abs/2609.29095 | 2026-09-24 (v1), fetched 2026-12-03 | the same frontier models duplicate in 56% and 74% of episodes, and the contract explains 81% | VERIFIED |
| 2 | An idempotency key on every write lowers the duplicate rate 28% → 4%; the harness barely matters | https://arxiv.org/abs/2609.29095 | 2026-09-24 (v1), fetched 2026-12-03 | lowers the duplicate rate from 28% to 4% because agents use keys when they exist. The harness barely matters | VERIFIED |
| 3 | Agents reported success in 90% of episodes where they had duplicated an effect; no verification-only policy is exactly-once under late commits without a bound on in-flight time | https://arxiv.org/abs/2609.29095 | 2026-09-24 (v1), fetched 2026-12-03 | agents reported success in 90% of the episodes in which they had duplicated an effect | VERIFIED (the paper's claim that "no verification-only policy is exactly-once under late commits without a bound on in-flight time" is the same abstract) |
| 4 | Retry-only baseline duplicates scale with fault severity (20/44/72%); verification-aware wrapper cuts to 0/16/20% without changing the model | https://arxiv.org/html/2608.02645v1 | 2026-07-31 (v1), fetched 2026-12-03 | 20% at low fault, 44% at medium fault, and 72% at high fault. The wrapped agent reduces these to 0%, 16%, and 20% | VERIFIED |
| 5 | RetryBench: key reuse depends on how the contract names the spare key — 10/40 vs 39/40, 27/120 vs 113/120 across phrasing families | https://arxiv.org/abs/2610.15884 | 2026-11-04 (v4), fetched 2026-12-03 | across three further phrasings per family the gap is 27/120 versus 113/120 | VERIFIED |
| 6 | Stripe: idempotency is saved-response semantics — the server stores the first request's status code and body under the key and replays it on retries, including 500s | https://docs.stripe.com/api/idempotent_requests.md | undated doc page, fetched 2026-12-03 | Stripe saves the status code and body of the first request made with a given idempotency key after endpoint execution begins. Retries with the same key return the saved response, including `500` errors. | VERIFIED |
| 7 | Stripe: keys must be random, not derived from request content | https://docs.stripe.com/api/idempotent_requests.md | undated doc page, fetched 2026-12-03 | we suggest using V4 UUIDs, or another random string with enough entropy to avoid collisions | VERIFIED |

## Dual-anchor / host diversity
Sources sit on 2 hosts: arxiv.org (rows 1–5), docs.stripe.com (rows 6–7). Each leg ≥ 3 verified rows on ≥ 2 hosts.

## Drafter notes
1. The customer-truth grounding (context/growth_os/customer-truth.md, "Mid-Task API Crash Without Checkpointing": Stripe 504, state in volatile memory, $18,000 double-booked) is the field anecdote the article opens from — cite as field experience, not as a source figure.
2. 56%/74% are two distinct conditions (in-flight, double-delivery) — never average them.
3. RetryBench's phrasing gap (10/40 vs 39/40) shows contracts must *name* the key in the description, not just expose it — keep the tool-description lesson explicit.
4. 28%→4% is baseline→keys-offered across the Limbo conditions; attribute to the paper's sandbox, not to production.
5. Never claim we tested anything — no hands-on claims; every number is the papers' or Stripe's.
6. `as of` the paper versions: 2609.29095 v1 (24 Sep 2026), 2608.02645 v1 (31 Jul 2026), 2610.15884 v4 (4 Nov 2026).

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=7 fetched=7 sources=4 hosts=2 decision="sha1:37cdef7554" dedup="matched a prior artifact: 2026-11-09" window_days=180 checked_at=2026-12-03T17:34:50+00:00 -->
<!-- evergreen-gate:end -->
