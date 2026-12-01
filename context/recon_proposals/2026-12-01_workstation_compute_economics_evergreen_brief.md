# Evergreen Brief: workstation_compute_economics — 2026-12-01

**Archetype:** evergreen
**kind:** evergreen | **evergreen:** true
**Vertical:** workstation_compute_economics (Autonomous Tech Workstations & AI Compute Economics)
**Persona:** infra_engineer (Infrastructure / ML engineer; deep technical; wants "real numbers, caveats, reproduction details")

**Working title (draft):** "Your Fine-Tune Fits in 48GB"

**Decision the reader is facing:** What hardware to buy for in-house fine-tuning of open-weights models — a decision usually argued from API-token comparisons, but the actual gate is the VRAM arithmetic of the model size they want to own. The call: read the memory floor off the QLoRA results (a 65B-parameter model fine-tunes on a single 48GB GPU; the Guanaco result matched 99.3% of ChatGPT after 24 hours of fine-tuning on a single GPU), then size the box to the largest model class the team will ever own — not to the workload it runs this month.

**Durability:** The memory mathematics of quantized low-rank fine-tuning is a 2023-published, peer-validated result that does not expire with a model cycle: NF4 quantization plus frozen 4-bit weights plus adapters cuts the memory floor enough that a 65B model trains on one 48GB GPU while preserving full 16-bit task performance. Figures are dated snapshots **as of** the QLoRA paper (arXiv:2305.14314, 2023, retrieved 2026-12-01), the official QLoRA repository README (github.com/artidoro/qlora, retrieved 2026-12-01), and the Hugging Face bitsandbytes 4-bit integration blog (retrieved 2026-12-01). What decays is which card is the best 48GB-class buy this quarter; the rule "size the box to the memory floor of the model class, then decide rent vs own" does not.

**Thesis:** The in-house fine-tuning decision is usually argued as a token-price comparison, but that skips the only gate that can't be rented around: memory. The QLoRA paper measured that an approach fine-tuning more than 1,000 models can fine-tune a 65B-parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance — its Guanaco family reached 99.3% of ChatGPT's performance on the Vicuna benchmark after 24 hours of fine-tuning on a single GPU. That number is the purchase spec: one 48GB-class card is the floor for owning the 34B–65B class outright, a 24GB card owns the 7B–14B class, and anything smaller rents. A team that knows its largest owned model class can price the box in capex, not tokens, and decide what it rents instead of guessing.

**Lead:** From the vertical's `primary_angles` in `context/verticals.json` — "local llm fine-tuning hardware requirements vs commercial api" — read against the persona's `wants` in `context/personas.json` (`infra_engineer`: "real numbers, caveats, reproduction details"). Reinforced by `context/growth_os/customer-truth.md` Anecdote 3 (a legal-tech startup processing 200,000 contract clauses monthly cut a $14,200/month commercial API bill to $1,100 initial compute + $180/month power by fine-tuning open weights on its own rig) and `founder-voice.md` §workstation_compute_economics pillar 3 (fine-tuning open weights eliminates recurring API bills while preserving IP confidentiality). Prior corpus prices the *decision* as tokens (`published/2026-10-06_fine-tune-vs-rent-by-token`) and capex-vs-rent spread (`2026-10-06_local-ai-payback-cloud-gpu-spread`); none prices the *hardware floor* — how much VRAM the owned box must have to own a model class, which is the number the buyer actually shops with. GSC was not re-run for this brief (prior runs returned 0 candidate queries; thin impressions are bonus signal only, never a veto on a durable topic). NOT a news sweep: no 30-day window, no virality Judge.

**Sources (Pre-Flight Data Gate):**

| # | Source | URL | Retrieved | Figure/claim it supports | Vendor claim or measured? |
|---|---|---|---|---|---|
| 1 | Dettmers et al., "QLoRA: Efficient Finetuning of Quantized LLMs" (arXiv:2305.14314) | https://arxiv.org/abs/2305.14314 | 2026-12-01 | "reduces memory usage enough to finetune a 65B parameter model on a single 48GB GPU while preserving full 16-bit finetuning task performance"; Guanaco "reaching 99.3% of the performance level of ChatGPT while only requiring 24 hours of finetuning on a single GPU"; 4-bit NormalFloat (NF4), double quantization, paged optimizers; >1,000 models finetuned | measured |
| 2 | Official QLoRA repository README (UW NLP / artidoro) | https://github.com/artidoro/qlora | 2026-12-01 | Same abstract verbatim: 65B on a single 48GB GPU; Guanaco at 99.3% of ChatGPT, 24 hours on a single GPU; bitsandbytes quantization integrated with Hugging Face PEFT and transformers | measured (authors' release) |
| 3 | Hugging Face blog — "Making LLMs even more accessible with bitsandbytes, 4-bit quantization and QLoRA" | https://huggingface.co/blog/4bit-transformers-bitsandbytes | 2026-12-01 | 4-bit quantization integrated in transformers with QLoRA adapter training; quote of the abstract's 65B/48GB result; OpenAssistant/oasst1 training dataset referenced for Guanaco reproduction | vendor (primary-adjacent, HF is the integration owner) |

**De-dup:** Nearest prior artifacts: `published/2026-10-06_fine-tune-vs-rent-by-token.md` prices fine-tuning as a per-token rent-vs-own comparison — it never states a VRAM floor or a model-class sizing rule; this piece prices the *hardware* (which card the memory arithmetic forces). `2026-10-06_local-ai-payback-cloud-gpu-spread` and `2026-11-24 "One Build Costs $81 — $3 Is Compute"` price inference hours against rental; `2026-11-17 "Your Box's Hidden 79% Speed Cut"` prices the local box's throughput cut; `2026-11-17 "19 Minutes: Your Spot Discount's Real Bill"` prices interruption risk on rented training jobs. None sizes a purchase from the fine-tuning memory floor. Cross-vertical check: no published artifact argues model-class sizing from the QLoRA memory result.

**Candidate topics considered:**

| Topic | Usefulness | Durability | Evidence | Actionability | Composite | Verdict |
|---|---|---|---|---|---|---|
| The 48GB floor: sizing an in-house fine-tuning box from the QLoRA memory arithmetic | 9 | 9 | 3 verified sources, 3 hosts | 8 | 8.8 | proceed |
| Cloud fine-tuning token-price refresh (OpenAI/DeepSeek hosted FT pricing) | 7 | 4 | prices expire in weeks — news pipeline | 6 | 5.7 | drop — expires <90 days |
| Developer hardware debt index (thermal-laptop compile tax) | 8 | 9 | customer-truth anecdote only, no primary source | 7 | 7.5 | drop — under-sourced this run |

**Title guard:** must not repeat: "One Build Costs $81 — $3 Is Compute", "Your Box's Hidden 79% Speed Cut: Rent Is the Audit", "19 Minutes: Your Spot Discount's Real Bill".

## Gate result

<!-- evergreen-gate:start -->
<!-- evergreen-gate: helper=evergreen_gate.py rows=3 fetched=3 sources=3 hosts=3 decision="sha1:a1fa8dd2ab" dedup="matched a prior artifact: 2026-10-06_fine-tune-vs-rent-by-to" window_days=180 checked_at=2026-12-01T19:32:17+00:00 -->
<!-- evergreen-gate:end -->
