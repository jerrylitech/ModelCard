---
id: minimax-m3
name: MiniMax-M3
provider: MiniMax
family: MiniMax-M3
release_date: 2026-06-12
status: active
availability: open-weights
license: Custom Community License
architecture: MoE
total_params: 428B
active_params: 23B
context_window: 1000000
max_output_tokens: null
modalities:
  input:
    - text
    - image
    - video
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
  - multimodal-understanding
  - long-context
report_pdf: ./minimax-m3.pdf
sources:
  official_card: https://huggingface.co/MiniMaxAI/MiniMax-M3
  paper: https://arxiv.org/abs/2606.13392
  github: https://github.com/MiniMax-AI/MSA
  huggingface: https://huggingface.co/MiniMaxAI/MiniMax-M3
  modelscope: null
last_updated: 2026-12-29
---

# MiniMax-M3 & MiniMax Sparse Attention (MSA)

> **Original Report**: [minimax-m3.pdf](./minimax-m3.pdf) | **Release Date**: `2026-06-12` | **Availability**: `open-weights`
> **Links**: [arXiv:2606.13392](https://arxiv.org/abs/2606.13392) · [GitHub (`MiniMax-AI/MSA` Kernel)](https://github.com/MiniMax-AI/MSA) · [Hugging Face (`MiniMaxAI/MiniMax-M3`)](https://huggingface.co/MiniMaxAI/MiniMax-M3)

`minimax-m3.pdf` (*MiniMax Sparse Attention*) introduces **MSA**, the GQA-based blockwise sparse attention mechanism powering **MiniMax-M3** (a natively multimodal MoE model supporting 1M-token contexts). On a 109B-A6B native multimodal MoE trained on 3T tokens, MSA matches dense GQA while cutting per-token attention FLOPs by **28.4×** and achieving **14.2× prefill** and **7.6× decoding** wall-clock speedups on H800 at 1M context ([p. 1, Abstract & Fig. 1](./minimax-m3.pdf#page=1); [p. 12, §5.4 & Fig. 4](./minimax-m3.pdf#page=12)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Attention Mechanism** | MiniMax Sparse Attention (MSA): GQA + per-group blockwise Index Branch | [p. 1, Fig. 1](./minimax-m3.pdf#page=1); [p. 4, §3.1](./minimax-m3.pdf#page=4) |
| **Block & Selection Budget** | $B_k = 128$ tokens/block, $k = 16$ blocks/query (2,048 KV tokens/query) | [p. 6, §4.1](./minimax-m3.pdf#page=6); [p. 12, §5.4](./minimax-m3.pdf#page=12) |
| **MiniMax-M3 Scale** | 428B total / ~23B active MoE, 1M context (from HF release) | [p. 1, Abstract](./minimax-m3.pdf#page=1) |
| **Paper Ablation Backbone** | 109B total / 6B active, 41 layers (3 dense + 38 MoE, 128 routed + 1 shared) | [p. 8–9, §5.1](./minimax-m3.pdf#page=8) |

---

## 2. Key Technical Highlights

### 2.1 MSA Algorithm & Training Recipe
- **Per-GQA-Group Blockwise Selection**: Unlike DSA (single shared token-level index over MLA), MSA attaches a lightweight Index Branch ($Q^{\text{idx}}, K^{\text{idx}}$) that scores blocks via max-pooling and selects Top-$k$ blocks **independently per GQA group**, always including the local self-block ([p. 4, §3.1](./minimax-m3.pdf#page=4); [p. 13, §6](./minimax-m3.pdf#page=13)).
- **KL Alignment with Gradient Detach**: Because Top-$k$ is non-differentiable, the Index Branch is trained via a KL divergence loss against the Main Branch's group-averaged attention probabilities, with `stopgrad` on the Index Branch input so KL gradients never corrupt the backbone ([p. 5, §3.2, Eq. 9–11](./minimax-m3.pdf#page=5); [p. 25, §B.3](./minimax-m3.pdf#page=25)).
- **From-Scratch & CPT**: Supports both native sparse pretraining (`MSA-PT`) and 40B-token warmup continued pretraining from dense GQA checkpoints (`MSA-CPT`) ([p. 9, §5.1](./minimax-m3.pdf#page=9)).

### 2.2 GPU Kernel Co-Design (`MiniMax-AI/MSA`)
- **Exp-Free Top-$k$ Kernel**: Bypasses softmax `max/exp/sum` using raw scores and a per-thread register min-heap, achieving **5.1×** speedup over `torch.topk` and **3.7×** over TileLang at 128K ($k=16$) ([p. 6–7, §4.1 & Table 1](./minimax-m3.pdf#page=7)).
- **KV-Outer Sparse Attention**: Iterates over KV blocks in the outer loop and gathers associated queries, packing $\lceil 128/G \rceil$ query positions into $128\times 128$ score MMAs with pre-scheduled tile chunking to avoid atomics on attention sinks ([p. 7–8, §4.2](./minimax-m3.pdf#page=7)).

---

## 3. Benchmarks (109B-A6B 3T-Token Ablation, Table 2 & Table 3)

| Benchmark | Category | Full GQA | MSA-PT | MSA-CPT | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- |
| MMLU / MMLU-Pro | General | 67.0 / 38.5 | **67.2** / 38.8 | 66.8 / **39.1** | [p. 11, Table 2](./minimax-m3.pdf#page=11) |
| GSM8K / HumanEval | Math / Code | 76.2 / 61.0 | **77.7** / **64.0** | 73.7 / 57.9 | [p. 11, Table 2](./minimax-m3.pdf#page=11) |
| RULER-8K / RULER-32K | Retrieval | 79.8 / 75.0 | **84.2** / **77.5** | 77.2 / 75.7 | [p. 11, Table 2](./minimax-m3.pdf#page=11) |
| VideoMME / ChartQA | Multimodal | 41.11 / 75.0 | **45.48** / **75.4** | 39.65 / 71.4 | [p. 11, Table 2](./minimax-m3.pdf#page=11) |
| RULER-128K (after 140B ext.) | Long Context | 72.00 | — | **72.12** | [p. 12, Table 3](./minimax-m3.pdf#page=12) |

---

## 4. Personal Reading Notes & Takeaways

- Very clean Occam's razor design: Appendix C shows forced sink & large local windows aren't even needed once Indexer Warmup is used ([p. 29–30, §C.2–C.3](./minimax-m3.pdf#page=29)).
