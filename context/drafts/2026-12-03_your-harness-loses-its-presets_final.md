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

Two papers on agent harnesses landed on the same day, December 1, and they attack the same target from opposite ends. Microsoft's Freehand strips the vendor presets out of the harness and hands a frontier model a bare shell, its own memory and a meter. It beats the harnesses of Codex, Claude Code and Gemini CLI in all 11 settings by 5.1 points, at 49% lower cost [1]. The University of Texas's `ext` keeps harness policies but stops hand-writing them: the agent authors its own, and a formal verifier proves each one before it loads [2]. The middle tier of your harness — the prompts, tool timeouts and compaction rules fixed before the model ever sees the task — is what both papers delete.

<!-- tldr -->
## At a glance

A harness is the scaffolding around a model: the run loop, the context rules, the tool limits. Two papers published December 1 show that layer being emptied from above and below. If you tune it by hand, you are tuning the wrong thing.

<!-- tension -->
## The big picture

Freehand's finding is the eviction from above. "Mainstream harnesses decide a great deal on the model's behalf," the paper notes — prompts prescribe the task, tool suites and timeouts fix the actions, threshold compaction decides what is remembered [1]. Every one of those decisions is frozen before the model has seen the task. Remove them and the frontier model wins everywhere: the first-party harnesses lose all 11 settings, and a bash-only harness that still fixes its workflow and timeouts loses too [1]. The crossover is the tell. With weaker models, the first-party presets win again [1]. The presets are a crutch for weak models and a cage for strong ones — and the cage shrinks with each model generation, which is my reading rather than a finding in the paper.

`ext` is the eviction from below, and it starts from the failures the presets cause. Vanilla Claude Code, given a large build under a 100K context budget, compacted six times in 22 tool calls. It tripped a breaker after ten model requests, and both runs ended with zero of 204 and zero of 150 test outcomes [2]. The fixed 80%-threshold compaction policy "still falls back to the standard summarizing compaction at 90% of budget" [2]. The Texas team's answer is not a better vendor constant. They hand policy authorship to the agent, then borrow the design of eBPF (the Linux kernel's mechanism that checks every program before it loads): any policy an agent writes must pass a formal check, and the Z3 theorem prover shows it satisfies the operator's rules for every valid input [2]. The economics follow. Multi-hop research question answering moved from 33% to 53% full success at 0.92× run cost. Opus went from 14 of 27 solves to 22, at the same cost. And when the verifier's accept decision was used as the reward in reinforcement learning, valid policy generation rose from 12.5% to 97.8% [2].

The friction point is decision rights, and that is the real headline. Freehand says the model should decide more. `ext` says the agent can write the deciding logic itself — as long as a formal proof, not a human reviewer, holds the gate. Neither paper states what they share. The harness layer between model and operator is losing every unproven human-written rule, and what survives is a meter, a shell and a proof. That is why this lands on architects, not just benchmark watchers. If you are choosing compaction thresholds and timeout tables for a frontier model, you are hand-maintaining a layer both papers show is inert or failing. The gating instinct survives, but it moves: the gate you keep is the one that verifies, not the one that prescribes. That is where the older result still holds — [gate the step, not the model](/gate-the-step-not-the-model/).

<!-- by-the-numbers -->
## By the numbers

- **5.1 points on average:** Freehand's margin over the first-party harness of every frontier model, across 11 settings [1].
- **26 unseen violations:** policy mutations the formal verifier caught that fuzz testing missed [2].
- **0 of 204 test outcomes:** what both aborted Claude Code runs returned after the breaker tripped [2].

<!-- tactical-insight -->
## Where this bites first

The 49% saving is the least of it, in my view — the failures are the story. A preset compaction rule does not just lose a few points; it trips a breaker at ten model requests and the run returns nothing [2]. Three things follow for the people closest to this. First, your frontier-model harness: Freehand makes every first-party harness the losing baseline, so a harness upgrade may beat another model tier bump — that trade is my inference, not their claim. Second, verifier-as-reward: making proof acceptance the training signal turned a 12.5% valid-policy rate into 97.8% [2], which points at policy authorship becoming a trained skill rather than a prompt trick. Third, the crossover: presets still win below the frontier line, so teams on cheaper models should keep their thresholds for now.

<!-- nuanced-takeaway -->
## The catch

Both results are early, and neither has run in your environment — I keep that in view before rewriting anyone's harness budget. Freehand's edge holds across five domains and three model families [1], but its decide-everything recipe trades predictability for points: an open harness gives you fewer fixed points to audit when a run goes wrong. `ext`'s verifier proves a policy against the rules you wrote. It proves conformance, not competence. A policy that burns 40% of your budget but breaks no rule passes. The direction is real, and the day it moved was December 1. But the harness you ship still has to be the one you can debug.

## Sources

- [1] Microsoft, "Freehand: The Bitter Lesson Comes to Agent Harnesses" — https://arxiv.org/abs/2612.02442
- [2] Yifeng Wang, Aditya Akella, "Agent Harnesses Need Their eBPF" — https://ut-infraai.github.io/2026/12/01/agent-harnesses-need-their-ebpf/
