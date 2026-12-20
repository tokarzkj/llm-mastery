# LLM Mastery

> A public learning journal: from "uses LLMs" to building, tuning, and serving
> them — with every benchmark, note, and project committed along the way.

A self-paced curriculum for going from "uses LLMs" to "builds, tweaks, tunes, and serves LLMs" — designed for a single consumer GPU (reference build: RTX 5070 Ti, 16 GB VRAM, Ubuntu 26.04), adaptable to anything with ≥8 GB VRAM.

**Why 16 GB is ideal for learning:** big enough to fine-tune 4B-8B models and serve real traffic; small enough that you must actually understand quantization, KV caches, and memory budgets instead of hiding behind scale.

**The meta-strategy:** every phase ends in a *public artifact* (repo, benchmark writeup, fine-tuned model on Hugging Face). Public artifacts are the résumé in this field.

---

## Disclaimer — how to use this (and AI) honestly

The curriculum in this repo was structured with AI assistance. That is the
**only** thing AI is for here: structure, review, and identifying
deficiencies. It is not a shortcut around the work.

- **You watch the videos. You read the papers. You write the code.** Every
  resource linked here was authored by someone who put in the hours — the
  expectation is that you digest *their* material yourself, not an AI's
  summary of it.
- If you catch yourself asking an AI what a video said instead of watching
  it, that's the failure mode this repo exists to prevent. Close the tab,
  watch the video.
- Deficiency-finding is the legitimate role: having AI review your tokenizer,
  grade your phase notes, or stress-test your mental model *after* you've
  done the work — that's what makes the loop tighter, not cheaper.

**Support the authors.** This curriculum is built on the generosity of people
who publish world-class material — often free. Support them in whatever
manner they accept: watch Karpathy's videos on his channel and subscribe; buy
the textbooks (and donate when they're free, like Prince's *Understanding
Deep Learning*); star and sponsor the open-source projects (llama.cpp, vLLM,
Hugging Face); attend talks; cite sources. If a resource carried you through a
phase, paying it forward is part of finishing the phase.

---

## Using this template

Fork this repo, then treat `main` as **your** journal: fill in `LOG.md`, add notes, commit benchmarks and projects as you go. The curriculum itself lives on the `template` branch:

- **Start here:** Phase 0 below. One video, one exercise, then Phase 1.
- **Weekly cadence:** see the table near the bottom; the `LOG.md` template is pre-loaded.
- **Curriculum updates:** improvements land on the `template` branch of the upstream repo. Pick them up with `git remote add upstream <original-url> && git fetch upstream && git merge upstream/template`.
- **Your progress never syncs back** — merge conflicts in `LOG.md` are a feature, not a bug.
- **Session tooling:** the repo ships opencode helpers — a `/break` command (updates the gitignored `SESSION.md` handoff, prints resume instructions) and a `session-recovery` skill that reconstructs state in any future session. `AGENTS.md` is picked up automatically when you start opencode in this directory; the skill reads it too.
- **Clean start:** forking inherits the upstream journal's history. If you'd rather begin with an empty journal, run `git checkout -B main template` after forking — `template` stays your curriculum.

The lab this curriculum was written against (build your own — any GPU with ≥8 GB VRAM works):

| Stack | Purpose |
|---|---|
| Ollama (`localhost:11434`) | Fastest path to running models; OpenAI-compatible API |
| llama.cpp (built from source, CUDA) | Read-the-source learning; quantization; benchmarking |
| Modular MAX + Mojo (via pixi) | Modern serving stack; custom GPU kernels in Mojo |
| CUDA toolkit (nvcc) | Compiling llama.cpp; CUDA experiments |

Quick reference:
```bash
# Ollama
ollama run qwen3.5:4b
curl localhost:11434/api/generate -d '{"model":"qwen3.5:4b","prompt":"hi"}'

# llama.cpp (server + bench)
cd <your-llama.cpp-checkout> && ./build/bin/llama-server -m <gguf> -ngl 99
./build/bin/llama-bench -m <gguf>

# MAX
cd <your-max-project> && pixi run max generate --model <hf-repo> --devices gpu
```

---

## Phase 0 — Orientation (1 week)

**Goal:** a mental map of the whole pipeline, so nothing later feels like magic.

### Do
- [ ] Watch Karpathy's **"[1hr Talk] Intro to Large Language Models"**: https://www.youtube.com/watch?v=zjkBMFhNj_g
- [ ] In `notes/phase-0.md`, write the 6 stages in your own words: data → tokenizer → pretraining → fine-tuning/RLHF → inference → serving. You'll revise this at every phase. **Blank spots are expected** — mark them as questions; later phases exist to fill exactly those. (The 1h talk is strong on the training half, sketchy on tokenization/inference/serving.)

### Checkpoint
You can explain to a rubber duck why an LLM predicts *tokens*, not words — and why that matters.

---

## Phase 1 — Tokenization, Build-First (1–2 weeks)

**Goal:** know exactly how text becomes numbers — by building it before watching anyone else do it.

The exercise lives in `projects/tokenizer/` (scaffold + test suite included):

### Do
- [ ] Read `projects/tokenizer/README.md`, run `data/get_data.sh`
- [ ] Implement `train()` in `tokenizer.py` from scratch — no video first, let the tests drive
- [ ] Pass all 5 tests in `tests/test_tokenizer.py` (round-trip ASCII/unicode, empty, determinism, compression)
- [ ] *Then* watch Karpathy's **"Let's build the GPT Tokenizer"** and compare his choices with yours
- [ ] Stretch: GPT-2-style regex pre-tokenization; save/load vocab; tokens-vs-vocab_size curve

### Checkpoint
You can explain why LLMs can't count the letters in "strawberry" — because you built the reason.

### Resources
- **Karpathy — "Let's build the GPT Tokenizer"** (watch AFTER implementing): https://www.youtube.com/watch?v=zduSFxRajkE
- **minbpe** (Karpathy's reference implementation — compare, don't copy): https://github.com/karpathy/minbpe
- **Paper: Sennrich et al. — "Neural Machine Translation of Rare Words with Subword Units"** (the original BPE-for-NLP paper, arXiv 1508.07909): https://arxiv.org/abs/1508.07909
- **tiktoken** (OpenAI's tokenizer — the test suite compares compression against it): https://github.com/openai/tiktoken

---

## Phase 2 — Build a Transformer From Scratch (4–6 weeks)

**Goal:** never treat the model as a black box again.

### Do
- [ ] Watch Karpathy's *Neural Networks: Zero to Hero* series end-to-end
- [ ] Reimplement (do not copy-paste) micrograd → makemore → minGPT-style model in PyTorch
- [ ] Implement scaled dot-product attention, causal masking, multi-head attention, residual stream, LayerNorm/RMSNorm from scratch
- [ ] Train a 10M-param model on your GPU; watch and interpret loss curves
- [ ] Write a blog post: "What I learned building GPT from scratch"

### Checkpoint
You can draw the entire forward pass on a whiteboard: where every matrix comes from, what shape it is, and why.

### Resources
- **Karpathy — Neural Networks: Zero to Hero** (video series, the core of this phase): https://karpathy.ai/zero-to-hero.html
- **Karpathy — "Let's build GPT: from scratch, in code, spelled out"**: https://www.youtube.com/watch?v=kCc8FmEb1nY
- **Karpathy — "Deep Dive into LLMs like ChatGPT"** (big-picture context): https://www.youtube.com/watch?v=7xTGNNLPyMI
- **3Blue1Brown — Neural Networks series** (intuition for backprop + attention chapters): https://www.3blue1brown.com/topics/neural-networks
- **The Annotated Transformer** (line-by-line paper → code, Harvard NLP): https://nlp.seas.harvard.edu/annotated-transformer/
- **minGPT** (reference implementation): https://github.com/karpathy/minGPT
- **nanoGPT** (leaner successor): https://github.com/karpathy/nanoGPT
- **Raschka — *Build a Large Language Model (From Scratch)*** (textbook that follows exactly this path): https://github.com/rasbt/LLMs-from-scratch
- **Paper: "Attention Is All You Need"** (arXiv 1706.03762): https://arxiv.org/abs/1706.03762

---

## Phase 3 — Inference Internals (4–6 weeks)

**Goal:** understand why tokens/sec and VRAM are what they are. You will need at least one engine installed (Ollama is the fastest path).

### Do
- [ ] Run `llama-bench` across quant levels (Q4_K_M vs Q8_0 vs F16) on the same model; build a size/quality/speed table in `benchmarks/`
- [ ] Convert a Hugging Face model to GGUF yourself with `convert_hf_to_gguf.py`
- [ ] Learn the knobs in `llama-server`: KV cache type (f16/q8_0/q4_0), context length, batch size, flash attention — measure each one's effect
- [ ] Read llama.cpp source: `llama_decode` path, KV cache implementation, ggml tensor library
- [ ] Read the FlashAttention and PagedAttention papers (links below); write a one-page summary of each in `notes/`
- [ ] Experiment: why does generation slow down as context grows? Prove it with numbers.
- [ ] Benchmark Ollama vs raw llama.cpp vs MAX on the same model + hardware; publish the table

### Checkpoint
You can explain the full memory budget: weights + KV cache + activations, and predict tokens/sec before running.

### Resources
- **llama.cpp** (the source IS the curriculum): https://github.com/ggml-org/llama.cpp
- **GGML tensor library**: https://github.com/ggml-org/ggml
- **Paper: FlashAttention** (arXiv 2205.14135): https://arxiv.org/abs/2205.14135
- **Paper: FlashAttention-2** (arXiv 2307.08691): https://arxiv.org/abs/2307.08691
- **Paper: PagedAttention / vLLM** (arXiv 2309.06180): https://arxiv.org/abs/2309.06180
- **Lilian Weng — "Large Transformer Model Inference Optimization"**: https://lilianweng.github.io/posts/2023-01-10-inference-optimization/
- **vLLM docs** (production serving concepts): https://docs.vllm.ai/
- **Paper: GPTQ** (post-training quantization, arXiv 2210.17323): https://arxiv.org/abs/2210.17323
- **Paper: AWQ** (activation-aware quantization, arXiv 2306.00978): https://arxiv.org/abs/2306.00978
- **Paper: Speculative decoding** (Leviathan et al., arXiv 2211.17192): https://arxiv.org/abs/2211.17192
- **Hugging Face GGUF docs**: https://huggingface.co/docs/hub/gguf

---

## Phase 4 — Fine-Tuning & Tweaking (6–8 weeks)

**Goal:** the phase most industry work actually consists of.

### Do
- [ ] Learn LoRA and QLoRA theory (papers below), then practice with Unsloth (very 16 GB-friendly) and Hugging Face PEFT
- [ ] Fine-tune Qwen3-4B (or similar) on a domain dataset you actually care about
- [ ] Master chat templates, system prompts, and dataset formatting (this is half the quality battle)
- [ ] Learn evals: run `lm-evaluation-harness` before AND after fine-tuning — "it seems better" is not a result
- [ ] Try a preference-tuning method (DPO) on a small model
- [ ] Ship the fine-tuned model to Hugging Face Hub with a model card

### Checkpoint
You've shipped a model whose behavior measurably changed, with before/after eval numbers.

### Resources
- **Unsloth docs** (fine-tuning on consumer GPUs): https://docs.unsloth.ai/
- **Hugging Face PEFT docs**: https://huggingface.co/docs/peft
- **Hugging Face TRL docs** (SFT/DPO/RLHF tooling): https://huggingface.co/docs/trl
- **HF smol-course** (hands-on fine-tuning course): https://github.com/huggingface/smol-course
- **Paper: LoRA** (arXiv 2106.09685): https://arxiv.org/abs/2106.09685
- **Paper: QLoRA** (arXiv 2305.14314): https://arxiv.org/abs/2305.14314
- **Paper: InstructGPT** (why instruction tuning + RLHF works, arXiv 2203.02155): https://arxiv.org/abs/2203.02155
- **Paper: DPO** (Direct Preference Optimization, arXiv 2305.18290): https://arxiv.org/abs/2305.18290
- **EleutherAI lm-evaluation-harness**: https://github.com/EleutherAI/lm-evaluation-harness
- **Lilian Weng — "Prompt Engineering"**: https://lilianweng.github.io/posts/2023-03-15-prompt-engineering/

---

## Phase 5 — Serving & Production (3–4 weeks)

**Goal:** the layer companies actually pay for.

### Do
- [ ] Run vLLM and `max serve` side by side on the same model; benchmark concurrent requests
- [ ] Understand continuous batching, throughput-vs-latency tradeoffs, prefix caching
- [ ] Build one end-to-end app: your Phase 4 fine-tuned model behind an OpenAI-compatible API, with streaming
- [ ] Add observability: tokens/sec, TTFT (time-to-first-token), queue depth under load

### Checkpoint
A load-tested serving setup: known req/s at known latency, documented in `benchmarks/`.

### Resources
- **vLLM docs**: https://docs.vllm.ai/
- **Modular MAX docs** (serving + MAX pipelines): https://docs.modular.com/max/
- **OpenAI API reference** (the de-facto serving interface everyone copies): https://platform.openai.com/docs/api-reference
- **Lilian Weng — "LLM Powered Autonomous Agents"**: https://lilianweng.github.io/posts/2023-06-23-agent/
- **Lilian Weng — "The Transformer Family"** (architecture variants): https://lilianweng.github.io/posts/2020-04-07-the-transformer-family/

---

## Phase 6 — Go Deep on One Thing (ongoing)

Pick a differentiator and contribute. One deep skill beats shallow knowledge of ten.

| Path | Why it's valuable | Start here |
|---|---|---|
| **GPU kernels (Mojo/CUDA)** | Rare skill; MAX ships a Mojo-based custom-ops path | Modular custom-ops tutorial + "Programming Massively Parallel Processors" (textbook below) |
| **Evals & data** | Every team needs it, almost nobody does it well | lm-evaluation-harness PRs; build an eval suite for a domain |
| **Quantization research** | Consumer-GPU inference depends on it | Implement a quant scheme; contribute to llama.cpp |
| **Fine-tuning specialty** | Direct commercial demand | Public fine-tuned models with eval writeups |

- [ ] Pick your path
- [ ] Open at least one merged PR (llama.cpp, lm-evaluation-harness, vLLM, MAX are all active)
- [ ] Publish a technical writeup of what you learned

### Resources
- **CUDA C++ Programming Guide** (NVIDIA): https://docs.nvidia.com/cuda/cuda-c-programming-guide/index.html
- **Modular MAX custom ops (Mojo) docs**: https://docs.modular.com/max/tutorials/
- **Mojo language docs**: https://docs.modular.com/mojo/
- **llama.cpp good-first-issues**: https://github.com/ggml-org/llama.cpp/contribute

---

## Reference Library (read as needed, not front-to-back)

### Textbooks
- **Raschka — *Build a Large Language Model (From Scratch)*** — the Phase 2–3 companion: https://github.com/rasbt/LLMs-from-scratch
- **Prince — *Understanding Deep Learning*** (free PDF): https://udlbook.github.io/udlbook/
- **Goodfellow, Bengio, Courville — *Deep Learning*** (free): https://www.deeplearningbook.org/
- **Jurafsky & Martin — *Speech and Language Processing*** (free 3rd-ed draft; transformer + LM chapters): https://web.stanford.edu/~jurafsky/slp3/
- **Alammar & Grootendorst — *Hands-On Large Language Models***: https://www.llm-book.com/
- **Zhang, Lipton, Li, Smola — *Dive into Deep Learning*** (free, PyTorch-based): https://d2l.ai/
- **Kirk & Hwu — *Programming Massively Parallel Processors*** (the GPU kernel bible, for Phase 6)

### Blogs worth following
- **Lilian Weng**: https://lilianweng.github.io/ (deepest technical blog in the field)
- **Jay Alammar — The Illustrated Transformer**: https://jalammar.github.io/illustrated-transformer/
- **Sebastian Raschka (Ahead of AI)**: https://magazine.sebastianraschka.com/
- **Hugging Face blog**: https://huggingface.co/blog
- **Modular blog**: https://modular.com/blog

### Papers that shaped the field (skim in order)
1. Attention Is All You Need (2017) — https://arxiv.org/abs/1706.03762
2. GPT-2 — "Language Models are Unsupervised Multitask Learners" — https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
3. GPT-3 (arXiv 2005.14165) — https://arxiv.org/abs/2005.14165
4. Scaling Laws for Neural LMs (arXiv 2001.08361) — https://arxiv.org/abs/2001.08361
5. Chinchilla / compute-optimal scaling (arXiv 2203.15556) — https://arxiv.org/abs/2203.15556
6. LLaMA (arXiv 2302.13971) — https://arxiv.org/abs/2302.13971
7. InstructGPT (arXiv 2203.02155) — https://arxiv.org/abs/2203.02155
8. LoRA (arXiv 2106.09685) — https://arxiv.org/abs/2106.09685
9. FlashAttention (arXiv 2205.14135) — https://arxiv.org/abs/2205.14135
10. PagedAttention / vLLM (arXiv 2309.06180) — https://arxiv.org/abs/2309.06180

### Courses (optional structure, if you want lectures)
- **Stanford CS336 — Language Modeling from Scratch** (lectures online): https://stanford-cs336.github.io/
- **Stanford CS224N — NLP with Deep Learning**: https://web.stanford.edu/class/cs224n/
- **Hugging Face LLM Course** (free, practical): https://huggingface.co/learn/llm-course/chapter1/1
- **fast.ai — Practical Deep Learning**: https://course.fast.ai/

---

## Cadence

| Week | Focus |
|------|-------|
| 1 | Phase 0 — Orientation |
| 2–3 | Phase 1 — Tokenizer project (build-first) |
| 4–8 | Phase 2 — Transformer from scratch |
| 9–14 | Phase 3 — Inference internals |
| 15–22 | Phase 4 — Fine-tuning & tweaking |
| 23–26 | Phase 5 — Serving & production |
| 27+ | Phase 6 — Specialization (ongoing) |

**Weekly loop:** weekend = new material + start the exercise. Weekdays = one 1 h session. Friday = write 3 sentences in `LOG.md`: what clicked, what's still fuzzy, what's next. Paste benchmark tables and loss curves as you produce them.

---

## Repo Layout

```
llm-mastery/
├── README.md          ← this file: the plan
├── LOG.md             ← weekly progress log (retros, results, curves)
├── series/            ← side series (parallel tracks): interpretability, ...
├── notes/             ← phase notes, paper summaries
├── benchmarks/        ← llama-bench / vLLM / MAX results, your own tables
└── projects/          ← from-scratch GPT, fine-tuned models, serving apps
```

## Side Series

Parallel tracks that run alongside the main phases when you want depth in a
specialization:

- **[Interpretability & Ablation Lab](series/interpretability.md)** — open
  the black box: head ablations, induction heads, circuits, SAEs. The model
  ladder (GPT-2 → Pythia → Qwen3 → OLMo-2) and six starter experiments.

## Progress

- [ ] Phase 0 — Orientation
- [ ] Phase 1 — Tokenizer project
- [ ] Phase 2 — Transformer from scratch
- [ ] Phase 3 — Inference internals
- [ ] Phase 4 — Fine-tuning & tweaking
- [ ] Phase 5 — Serving & production
- [ ] Phase 6 — Specialization + first merged PR
