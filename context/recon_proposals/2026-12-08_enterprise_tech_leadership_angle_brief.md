# Angle Brief: enterprise_tech_leadership — 2026-12-08
**Angle Type:** Single-Signal
**Winner:** "DoorDash Cut AI Search Costs 98% by Owning the Seam" — a production engineering team decoupled evidence retrieval from the reasoning model behind one MCP-compatible gateway and cut search costs by more than 98% while accuracy held, because the savings lived in the interface, not the model.
**Scores:** N=9 A=9 S=8 → Composite=8.7
**Hook:** DoorDash's query-intent system asked "450 north" and had to know it was a brewery, not a restaurant. Native search grounding made that easy to enable and impossible to control — so the platform team built Decoupled Search Grounding: retrieval decisions, provider choice, caching and retrieval depth moved out of the model vendor's API into a shared layer, and the QIU evaluation landed at >98% lower search cost with accuracy matched or slightly exceeded.
**Tension:** Native search couples the agent, the model and the search provider — so two agents asking the same question pay twice, per-query cost is invisible, and a vendor repricing touches the model integration. The teams that own the seam get a cost and control lever; the teams that don't re-buy their grounding inside every model contract.
**Target reader:** eng_leader
**Single claim to defend:** DoorDash's Decoupled Search Grounding cut search costs by more than 98% in its QIU evaluation without losing accuracy, because it moved grounding (provider choice, cache, retrieval depth, observability) into a shared MCP-compatible gateway instead of the model provider's native-search API.
**Runner-ups + why rejected:**
- **Synthesis #1 ⨂ #3 (DSG ⨂ Mistral Vibe, "chonky codebases"):** both legs primary and in-window, but the composite (~8.1) fails the precedence rule — it does not beat the single-signal DoorDash candidate by ≥0.3. Mistral Vibe retained as a corroborating line on where coding agents are heading (large existing codebases), never as an anchor.
- **#2 janlukas self-hosting (N=7 A=6 S=8 → 7.0):** demoted under the desk-wide de-dup — the sibling vertical personal_microeconomics_tinkering_tax published "The Tinkering Tax Moved to Memory" (2026-12-05, giniloh.com) anchored on this exact post; a figure another vertical anchored this week may stay as corroborating only.
- **#4 HN thread on the DoorDash post:** engagement evidence, corroborates shareability (268 points), not a standalone anchor.
- **Seed block: `rows=4 candidates=0`.** A legitimate "no valid pair": the strongest legs collide on *where cost control lives* (a measurement of decoupled grounding against a product design for big codebases), which the archetype token layer cannot see — the same documented blind spot as measurement-axis pairs. Recorded as an input, not a verdict.

**Anchors/citations (all URLs appear in the signals file):**
- Primary anchor: https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/
- Corroborating engagement: https://news.ycombinator.com/item?id=50703563
- Corroborating trend line: https://mistral.ai/products/vibe/
