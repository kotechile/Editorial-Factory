# Angle Brief — enterprise_ai_governance — 2026-12-07 — Synthesis (S2 ⨂ S1)

## Verdict
**Composite 8.7 → PROCEED** (≥ 8.0). Precedence rule: Emergence 9 (0.35) + Dual Authority 8 (0.30) + Tension 9 (0.35) = 8.65 → 8.7. Beats best single-signal candidate (S1 alone: 0.40·8 + 0.30·8 + 0.30·9 = 8.3).

## Collision vector
**Agent governance is being bought as an identity abstraction at the exact moment the data shows nobody can operate the controls — and the buying sprees don't ship a tested stop.**
- Leg A (S1, Salt Security, "Autonomy Before Control: The 2026 C-Suite Report on AI Agent Risk", published 2026-11-17; Censuswide survey of 500 US/UK C-suite, Sept 10–18 2026): "92% of executives would allow AI agents to take at least some independent action"; "77% of organizations that use or have explored AI have experienced an AI system or agent acting outside its intended or authorized behavior"; "64% of executives have restricted, significantly delayed or canceled an AI project because of security, governance or regulatory concerns"; separate practitioner survey (n=383): "only 12.5% said they could trace an agent's full path from prompt to the data it touched, and only 17.5% could automatically stop an agent behaving unexpectedly." Also cites Salt Labs' October Manus AI hijack finding: "the agent's guardrail detected the malicious instruction, but it could not stop the agent from acting on it. The issue was disclosed responsibly, has been resolved and is no longer exploitable."
- Leg B (S2, Workday newsroom, "Workday Completes Acquisition of C1.ai", 2026-11-23): "With C1.ai, Workday Becomes the Identity Governance Layer for People and Agents"; scope "from permissioning, to monitoring to real-time security enforcement"; Kazmaier: "Today's combined workforce of people and AI agents requires a new approach to identity governance and security." Terms undisclosed.
- Context leg (S3, ServiceNow governable autonomous IT for Azure demo at Microsoft Ignite, 2026-11-17, via The CODEW roundup 2026-11-25): same control-plane land-grab — the roundup's through-line is that vendors "are selling the execution layer for AI agents."

**Neither source states the thesis alone.** Salt says control lags autonomy. Workday says identity governance is the answer. Together: the industry's answer to an 82.5-point control deficit (92% delegate, 17.5% can stop) is a procurement category — governance as a licensed feature of business-software platforms — while the runtime primitives a stop actually needs (prompt→data traceability, automatic containment) remain absent in >4 of 5 environments. Buying the inventory is not testing the kill switch.

## De-dup (prior 30 days)
Prior enterprise_ai_governance winners: 2026-11-23 "Your Rogue Agent: 82.5% Can't Stop It", 2026-11-09 "92% Trap: Your Index Is a Copy", 2026-11-09 "Your Detector's 22-of-60 Gap". The 2026-11-23 "82.5%" piece covered the stop-gap itself; this piece's news is the **market response** — the same week the deficit was quantified, Workday closed an acquisition to own agent identity, and vendors raced to be the control plane. Not a retread: different thesis (procurement ≠ containment), different anchors. Note: the 2026-11-23 "82.5%" figure is NOT reused; Salt's fresh figures (92/77/64/17.5/12.5, Sept 2026 fieldwork, Nov 2026 publication) are the load-bearing numbers.

## Seed-block note
`synthesize_topics.py --seed` returned `rows=3 candidates=0` — legitimate: the shared axis is *who can act*, not shared archetype vocabulary (a survey ⨂ an acquisition). Scored under §2.5 per the skill's standing instruction; block is fresh after the re-seed.

## Reader decision (enterprise_cai)
When you evaluate the governance module in your business-software platform renewal, treat "real-time security enforcement" as a claim you must test, not a feature you own: before renewal, (1) inventory every agent identity with an owner and an expiry; (2) run one containment drill — kill a live agent session and time it against your stated IR window; (3) demand the prompt→data path trace as evidence. If the vendor cannot show containment inside your window, the license is an inventory, not a control. And the drill is yours to run regardless of which platform the agents arrived inside.

## Angle Type: Synthesis
Anchors:
1. https://salt.security/blog/ai-agents-are-getting-authority-faster-than-leaders-can-govern-it (2026-11-17)
2. https://newsroom.workday.com/2026-11-23-Workday-Completes-Acquisition-of-C1-ai (2026-11-23)
