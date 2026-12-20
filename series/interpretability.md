# Series 1 — Interpretability & Ablation Lab

> A parallel track to the main phases: open the black box, poke the
> circuits, and build a defensible specialization while doing it.

**Why this series exists:** the thesis is that sole web development becomes
less valuable as LLM tooling commoditizes app-building. Interpretability,
evaluations, and inference engineering are specializations that get *more*
valuable — and interpretability is the deepest of the three. This series is
a starter: enough structure to go from "ablate a head" to reading circuit
papers without drowning.

**Honest scope:** this is a map, not a degree. The field moves fast; the
canonical results below are the stable floor.

---

## What interpretability is

Modern LLMs are grown, not programmed. Interpretability is the attempt to
reverse-engineer the grown thing: find the **features** (what a neuron or
direction represents), the **circuits** (how features compose into
behaviors), and the **phenomena** (superposition, in-context learning,
grokking (Power et al., 2022)). The classic results are all GPT-2-scale — which is exactly why
your 16 GB card is the right lab.

---

## The model ladder (what to hack on, in order)

| Tier | Model | Size | Why |
|---|---|---|---|
| 0 | GPT-2 small | 124M | The lab rat. Every known circuit documented. Millisecond ablations |
| 0 | TinyStories-33M | 33M (non-embedding) | Interpretable by design; retrainable overnight |
| 1 | Pythia-410M / 1.4B | 410M–1.4B | EleutherAI's science suite: 154 checkpoints per model across training — watch circuits *form* |
| 2 | SmolLM2-1.7B | 1.7B | HF's clean modern baseline |
| 2 | Qwen3-1.7B / 4B | 1.7B–4B | Current-gen mechanisms to dissect: GQA, QK-norm, RMSNorm |
| 3 | OLMo-2-0425-1B / OLMo-2-1124-7B | 1B–7B | Ai2 released data + code + checkpoints — the most completely open lineage |
| 3 | Llama-3.2-3B | 3B | The architecture everyone copies (gated download) |

**VRAM rule for ablation work:** hooks and activation caching roughly double
memory. Comfortable ceiling on 16 GB: ~4B bf16. GPT-2/Pythia-class models
let you run dozens of experiments per hour.

---

## The experiment ladder (each teaches one mechanism)

1. **Head ablation grid** — zero-ablate every attention head in GPT-2, one
   at a time; rank heads by damage. First surprise: most don't matter.
2. **Logit lens** (nostalgebraist, 2020) — apply final-layer unembedding to
   intermediate layers; watch predictions resolve layer by layer.
3. **Induction heads** — feed repeated text (A B ... A), find the head that
   completes B. Reproduce the Olsson et al. result in miniature.
4. **Checkpoint diffing** — same prompt through Pythia-410M at checkpoint 0
   vs final; patch activations from one into the other; localize what
   training added.
5. **Activation patching (causal; Geiger et al. 2021, Meng et al. 2022)** —
   corrupt a prompt, restore activations from the clean run, map which
   components carry the signal.
6. **Feature browsing** — explore trained sparse-autoencoder features on
   production models (Gemma, Llama, Qwen, OLMo and more) at
   [Neuronpedia](https://neuronpedia.org/) before training your own.

---

## Tools

- **TransformerLens** (TransformerLensOrg) — hooks, ablation, patching; the
  standard mech-interp library. (v4+ loads models via `TransformerBridge`;
  older tutorials may show the legacy `HookedTransformer` API):
  https://github.com/TransformerLensOrg/TransformerLens
- **nnsight** (NDIF team) — same spirit, remote-GPU friendly for big models: https://github.com/ndif-team/nnsight
- **SAELens** — training sparse autoencoders (later in the series): https://github.com/decoderesearch/SAELens

---

## Reading list (canonical, in order)

1. **Olah et al. (2020) — "Zoom In: An Introduction to Circuits"** — the
   founding manifesto: https://transformer-circuits.pub/2020/circuits/zoom-in/index.html
2. **Elhage et al. (2021) — "A Mathematical Framework for Transformer
   Circuits"** — residStream-as-communication, QK/OV decomposition:
   https://transformer-circuits.pub/2021/framework/index.html
3. **Olsson et al. (2022) — "In-context Learning and Induction Heads"** —
   the first big mechanistic story: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html
4. **Wang et al. (2022) — "Interpretability in the Wild: the IOI Circuit"**
   (arXiv 2211.00593) — a complete circuit, rigorously mapped:
   https://arxiv.org/abs/2211.00593
5. **Elhage et al. (2022) — "Toy Models of Superposition"** — why models
   pack more features than neurons:
   https://transformer-circuits.pub/2022/toy_model/index.html
6. **Bricken et al. (2023) — "Towards Monosemanticity"** — the founding
   sparse-autoencoder paper: https://transformer-circuits.pub/2023/monosemantic-features/index.html
7. **Templeton et al. (2024) — "Scaling Monosemanticity"** — SAE features
   at production scale (Claude 3 Sonnet): https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html

Papers 1–5 are the floor; 6–7 are where SAE work lives; the current
frontier (2025+) is attribution graphs / circuit tracing (Anthropic).

---

## Deliverables (public artifacts)

- [ ] Ablation-grid writeup: "which heads matter in GPT-2, measured"
- [ ] Induction-head reproduction with plots
- [ ] Checkpoint-diff notebook on Pythia
- [ ] A Neuronpedia exploration post: five surprising features, what they
      imply

## Checkpoint

You can (a) explain an induction head to a colleague with a whiteboard, and
(b) demonstrate one in GPT-2 with an ablation you ran yourself.

---

## Supporting the authors

This series stands on unusually generous research: **Anthropic** publishes
the transformer-circuits corpus openly (read and cite it); **EleutherAI** is
donation-funded (https://www.eleuther.ai/); **TransformerLens**,
**nnsight**, and **Neuronpedia** are open-source/community projects — star,
contribute, or sponsor their maintainers. Cite what you use.
