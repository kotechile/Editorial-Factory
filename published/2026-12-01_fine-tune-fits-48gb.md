---
title: Your Fine-Tune Fits in 48GB
vertical: workstation_compute_economics
kind: evergreen
archetype: evergreen
evergreen: true
persona: infra_engineer
one_big_thing: "The QLoRA results put a hard memory floor on in-house fine-tuning: a 65B-parameter model trained on a single 48GB GPU. Size the box to that arithmetic, not to a token price."
date: 2026-12-01
slug: fine-tune-fits-48gb
meta_title: "Your Fine-Tune Fits in 48GB"
meta_title_source: "derived_from_title"
meta_description: "In-house fine-tuning — retraining an open-weights model on your own data — is gated by one number most buyers never price: memory."
meta_description_source: "derived_from_lead"
image_path: "context/assets/illustrations/fine-tune-fits-48gb/featured.jpg"
image_style: "component_assembly"
image_model: "nanobanana"
image_alt: "Your Fine-Tune Fits In 48Gb. A single graphics card seated alone in the one filled slot of a compact workstation chassis on a steel"
image_caption: "Your Fine-Tune Fits In 48Gb: A 65B model fine-tunes on one 48GB card — size the box to memory, not token price."
image_credit: "Illustration: Editorial-Factory Intelligence Unit"
---

<!-- lead -->
In-house fine-tuning — retraining an open-weights model on your own data — is gated by one number most buyers never price: memory. The QLoRA paper measured that a 65B-parameter model can be fine-tuned on a single 48GB graphics processing unit (GPU), the card's own high-speed memory, while keeping full 16-bit task performance [1]. That result turns the "should we own a box?" argument from a token-price debate into arithmetic. Pick the largest model class you will ever own, read its memory floor, and the hardware decision prices itself.

<!-- tldr -->
## At a glance
This article sizes workstation hardware for in-house fine-tuning of open-weights models. For ML engineers, the QLoRA measurements make one 48GB GPU the floor that owns the 34B–65B model class — a purchase spec, not a token-price guess.

<!-- tension -->
## The floor decides the buy
The paper behind this rule is old enough to be load-bearing. I read it three times before I trusted how little it asks of the buyer. In 2023, Dettmers, Pagnoni, Holtzman and Zettlemoyer published QLoRA, a method for adapting large language models cheaply [1]. It leaves the base model frozen and stores it in 4 bits. Training happens only inside small adapter layers bolted on top. The team fine-tuned more than 1,000 models this way, at scales regular fine-tuning could not reach [1]. Their best model family, Guanaco, reached 99.3% of ChatGPT's results on the Vicuna benchmark. That took 24 hours on one GPU [1].

The method survives because its parts are public. The authors released their code and the CUDA (Compute Unified Device Architecture) kernels — the low-level programs that run 4-bit math on the card — for anyone to reuse [2]. Hugging Face then folded the same 4-bit approach into its transformers library, where the parameter-efficient fine-tuning (PEFT) tooling trains adapters on top of quantized weights [3].

Three mechanisms carry the memory saving. A new 4-bit data type, NormalFloat, stores weights in a format tuned to their normal distribution [1]. Double quantization then compresses even the constants that describe the quantization itself [1]. Paged optimizers absorb memory spikes that would otherwise crash a run [1]. The base model sits frozen and quantized; only the adapters train at higher precision [1].

Here is why this matters for a purchase. The floor is set by the model's size, not by its brand, so a vendor shipping a better model in the same class does not move the number. It is a fixed figure you can shop against. A team that knows its largest owned class knows its card before anyone quotes a price.

That ordering hurts teams who size hardware from this month's application programming interface (API) bill. Their box cannot hold the class they actually want to own. It helps teams that invert the order: floor first, tokens second. Then rent only the classes you decline to own.

## By the numbers
- **48GB, one GPU:** The memory in which QLoRA fine-tuned a 65B-parameter model while keeping 16-bit performance [1].
- **99.3% of ChatGPT:** Guanaco's score on the Vicuna benchmark after 24 hours on a single card [1].
- **1,000+ models:** The fine-tune sweep behind the paper's measurements [1].

<!-- tactical-insight -->
## Where the floor bites
The teams closest to this decision use the paper's numbers as a sizing table. A 24GB consumer card holds the 7B–14B class of open-weights models. The 48GB figure is what owns the 34B–65B class outright, on one card, with 16-bit task performance intact [1]. On this desk's field notes, one legal-tech team saw the inversion pay off: it processed hundreds of thousands of contract clauses monthly, and a five-figure commercial API bill became a four-figure one-time compute spend on its own fine-tuned rig. My reading of that anecdote is that it is the same arithmetic applied to the 14B class — nothing more exotic. Practitioners who already own a card report the trade from the other side: thousands of fine-tunes on one card buy the class the card can hold, at a real cost in throughput on every run — [2,000 fine-tunes on one card cost 5.5% of it](/2000-fine-tunes-one-card-55-throughput/) [4].

What I'd watch next is the gap between the floor and the spec sheet. The 48GB result is a bare minimum under the paper's own conditions. Longer sequences, larger batches and optimizer headroom all sit above it, which is why the floor should size the card's class and never its last gigabyte [1]. Anyone can reproduce the result with public parts: a quantized base model, PEFT adapters, and the OpenAssistant dataset the paper's runs trained on [3].

<!-- nuanced-takeaway -->
## The catch
A memory floor is not a workload forecast, in my view. The paper claims the fine-tuning fits and that results survive. It does not claim one 48GB card suits inference traffic, long agent loops, or serving many models at once. A team that buys purely on this floor can still be wrong about the box. But it will be wrong for a measurable reason, not a quoted one. The arithmetic also prices the class you own today: if your largest model is a 14B, the 48GB class is capital expense you can defer, and the floor says so as plainly as it says when you cannot.

<!-- internal-links -->

<!-- internal-links:start — generated from context/internal_links.json by scripts/internal_links.py; edits between these markers are overwritten -->
<!-- internal-link hint: "8-Hi HBM Costs More per Gigabit" -> /8-hi-hbm-costs-more-per-gigabit/ [same site (aichieve.net); same category; topical overlap: memory, price] Link "8-Hi HBM Costs More per Gigabit" in the section where the article touches memory, price. -->
<!-- internal-link hint: "Fine-Tune or Rent: The Denominator Decides Your Break-Even" -> /fine-tune-vs-rent-by-token/ [same site (aichieve.net); same category; topical overlap: fine-tune, model] Link "Fine-Tune or Rent: The Denominator Decides Your Break-Even" in the section where the article touches fine-tune, model. -->
<!-- internal-link hint: "Price of a GPU-Hour Is Now Set by Memory, Not Compute" -> /gpu-hour-price-set-by-memory/ [same site (aichieve.net); same category; topical overlap: memory, price] Link "Price of a GPU-Hour Is Now Set by Memory, Not Compute" in the section where the article touches memory, price. -->
## Related reading

- [8-Hi HBM Costs More per Gigabit](/8-hi-hbm-costs-more-per-gigabit/) — more on Major Purchases & Assets
- [Fine-Tune or Rent: The Denominator Decides Your Break-Even](/fine-tune-vs-rent-by-token/) — more on Major Purchases & Assets
- [Price of a GPU-Hour Is Now Set by Memory, Not Compute](/gpu-hour-price-set-by-memory/) — more on Major Purchases & Assets
<!-- internal-links:end -->

## Sources
- [1] Dettmers, Pagnoni, Holtzman, Zettlemoyer, "QLoRA: Efficient Finetuning of Quantized LLMs" — https://arxiv.org/abs/2305.14314
- [2] UW NLP / Artidoro Pagnoni, official QLoRA repository — https://github.com/artidoro/qlora
- [3] Hugging Face, "Making LLMs even more accessible with bitsandbytes, 4-bit quantization and QLoRA" — https://huggingface.co/blog/4bit-transformers-bitsandbytes
- [4] Your Fine-Tune Queue Costs You 5.5% Throughput — https://aichieve.net/2000-fine-tunes-one-card-55-throughput/
