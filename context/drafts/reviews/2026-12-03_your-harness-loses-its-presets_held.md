---
title: "Your Agent Harness Loses Its Presets: 49% Cheaper"
vertical: agentic_ai
meta_title: "Your Agent Harness Loses Its Presets: 49% Cheaper"
meta_description: "Two papers published the same day agree the preset tier of agent harnesses is finished: a bare shell beats every first-party harness by 5.1 points at 49% lower cost, and the presets that remain must be proved by a verifier."
primary_keyword: "agent harness"
secondary_keywords: [compaction threshold, verified agent policy]
kind: news
persona: ai_architect
one_big_thing: "Two papers published the same day reach opposite prescriptions that point at the same target: the preset tier of agent harnesses — fixed prompts, fixed tool timeouts, fixed compaction thresholds — is either outperformed by a bare shell or replaced by agent-authored policies a formal verifier proves before load."
date: 2026-12-01
date_source: anchors
slug: your-harness-loses-its-presets
synthesis: true
sources:
  - https://arxiv.org/abs/2612.02442
  - https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/
image_path: ""
image_style: ""
image_model: ""
image_alt: ""
image_caption: ""
image_credit: ""
---

<!-- lead -->
# Your Agent Harness Loses Its Presets: 49% Cheaper

Two papers landed on the same day, December 1, and they tear out the same layer from opposite ends. The layer is the agent harness — the scaffolding around a model that fixes the prompt, the tool limits and the memory rules before the model ever sees a task. Microsoft's Freehand deletes the vendor's presets from above: give the model a bare shell, its own memory and a meter, and it beats the built-in harnesses of Codex, Claude Code and Gemini CLI in all 11 settings by 5.1 points, at 49% lower cost [1]. A Texas team's `ext` deletes them from below: the agent writes its own rules, and a formal verifier proves each one before it loads [2]. What survives between model and operator is a meter, a shell, and a proof.

<!-- tldr -->
## At a glance

Two papers published December 1 argue the hand-tuned layer around AI agents is finished. One shows a bare shell beats every vendor preset; the other replaces presets with agent-written rules a verifier proves. Architects stop tuning thresholds.

<!-- tension -->
## The big picture

Freehand's paper is the eviction from above. "Mainstream harnesses decide a great deal on the model's behalf," it notes — the prompt prescribes the task, the tool suite and its timeouts fix the actions, and threshold compaction decides what gets remembered [1]. Compaction is the harness summarizing old context to free space, and every one of those calls is made before the model has read the task. Strip them out and a frontier model — the strongest tier — wins everywhere: the vendor harnesses lose all 11 settings, and so does a stripped-down rival that still fixes its own workflow and timeouts [1]. The tell is the crossover. With weaker models, the vendor presets win again [1]. They are a crutch for weak models and a cage for strong ones. My reading, held loosely: the cage shrinks with every model generation, so the presets are on borrowed time even where they still help.

`ext` starts from what the presets do when they fail. Vanilla Claude Code, given a large build under a 100K context budget, compacted six times in 22 tool calls. It tripped a breaker after ten model requests, and both runs ended with zero of 204 and zero of 150 test outcomes [2]. The fixed rule — compact when context hits 80% — "still falls back to the standard summarizing compaction at 90% of budget" [2]. So the shipped constant fails at its own job. The Texas team's answer is not a better constant. The agent authors its own policy, and the harness works like the Linux kernel's eBPF layer: any policy must pass a formal check before it loads, with the Z3 solver proving it satisfies the operator's rules for every valid input [2]. The economics follow. Multi-hop research question answering moved from 33% to 53% full success at 0.92× run cost. Opus went from 14 of 27 solves to 22, at the same cost [2]. And when the verifier's accept decision became the reward in reinforcement learning, valid policy generation rose from 12.5% to 97.8% [2].

The friction point is decision rights, and that is the real headline. Freehand says the model should decide more. `ext` says the agent can write the deciding logic itself — as long as a formal proof, not a human reviewer, holds the gate. Neither paper states what they share: the layer between model and operator is losing every unproven human-written rule. If you are picking compaction thresholds and timeout tables for a frontier model, you are hand-maintaining a layer both papers show is inert or failing. The gating instinct survives, but it moves — the gate you keep verifies, it does not prescribe. That is where the older result still holds: [gate the step, not the model](/gate-the-step-not-the-model/).

<!-- by-the-numbers -->
## By the numbers

- **5.1 points on average:** Freehand's margin over the vendor harness of every frontier model, across 11 settings [1].
- **26 unseen violations:** policy mutations the formal verifier caught that fuzz testing missed [2].
- **0 of 204 test outcomes:** what both aborted Claude Code runs returned after the breaker tripped [2].

<!-- tactical-insight -->
## Where this bites first

I read the failure table twice before it landed: a bad preset does not cost a few points, it kills the run — breaker at ten requests, zero tests passed [2]. Three things follow for teams closest to this. One: if you run frontier models, your harness choice is now the losing baseline, and a harness upgrade may be worth more than another model tier bump — that trade is my inference, not the paper's claim. Two: verifier-as-reward. Using proof acceptance as the training signal turned a 12.5% valid-policy rate into 97.8% [2], which points at policy writing becoming a trained skill rather than a prompt trick. Three: the crossover — presets still win below the frontier line, so teams on cheaper models should keep their thresholds for now.

<!-- nuanced-takeaway -->
## The catch

Both results are early, and neither has run in your environment. Freehand's edge holds across five domains and three model families [1], but its decide-everything recipe trades predictability for points: an open harness gives you fewer fixed places to audit when a run goes wrong. The `ext` verifier proves a policy against the rules you wrote — conformance, not competence. A policy that burns 40% of your budget but breaks no rule passes. The direction is real, and the day it moved is the day both papers dropped. But the harness you ship still has to be the one you can debug.

## Sources

- [1] Microsoft, "Freehand: The Bitter Lesson Comes to Agent Harnesses" — https://arxiv.org/abs/2612.02442
- [2] Yifeng Wang, Aditya Akella, "Agent Harnesses Need Their eBPF" — https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/
