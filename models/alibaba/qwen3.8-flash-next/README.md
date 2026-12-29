---
id: qwen3.8-flash-next
name: Qwen3.8-Flash-Next
provider: Alibaba
family: Qwen3.8
release_date: 2026-08-31
status: active
availability: open-weights
license: Apache-2.0
architecture: Hybrid
total_params: 125B (+51B off-accelerator n-gram)
active_params: 6B
context_window: 1000000
max_output_tokens: null
modalities:
  input:
    - text
  output:
    - text
capabilities:
  - reasoning
  - coding
  - multilingual
  - long-context
report_pdf: ./qwen3.8-flash-next.pdf
sources:
  official_card: https://arxiv.org/abs/2608.30320
  paper: https://arxiv.org/abs/2608.30320
  github: https://github.com/QwenLM
  huggingface: https://huggingface.co/Qwen
  modelscope: null
last_updated: 2026-12-29
---

# Qwen3.8-Flash-Next

> **Original Report**: [qwen3.8-flash-next.pdf](./qwen3.8-flash-next.pdf) | **Release Date**: `2026-08-31` | **Availability**: `open-weights`
> **Links**: [arXiv:2608.30320](https://arxiv.org/abs/2608.30320) · [GitHub (`QwenLM`)](https://github.com/QwenLM) · [Hugging Face (`Qwen`)](https://huggingface.co/Qwen)

Qwen3.8-Flash-Next is a sparse Mixture-of-Experts model with **125B total parameters (6B activated per token)** plus **51B parameters of off-accelerator n-gram embedding tables** prefetched from host memory, matching or beating the 397B-A17B predecessor on 8 of 14 pre-training benchmarks at 1/3 activated params and ~1/9 training FLOPs ([p. 1, Abstract & §1](./qwen3.8-flash-next.pdf#page=1)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Architecture** | Layer-wise Hybrid (3× Gated DeltaNet + 1× QSA/Full Attn) + MoE + Gated Residual | [p. 1–2, Fig. 1](./qwen3.8-flash-next.pdf#page=2) |
| **Total / Active Params** | 125B / 6B activated (+51B off-accelerator n-gram tables) | [p. 1, §1](./qwen3.8-flash-next.pdf#page=1) |
| **Context Window** | Evaluated up to 1M tokens | [p. 2, Efficiency](./qwen3.8-flash-next.pdf#page=2) |
| **Optimizer** | Muon (on split 2D linear weights) + AdamW (embeddings, router, GR low-rank) | [p. 2–3, Optimization](./qwen3.8-flash-next.pdf#page=3) |

---

## 2. Key Technical Highlights

### 2.1 Token Mixing: Gated DeltaNet (GDN) + Qwen Sparse Attention (QSA)
- **3:1 GDN-to-Attention Ratio**: Every block of 4 layers alternates 3 GDN linear-recurrence layers (using L2-normalized Q/K, short causal conv, and a bounded sigmoid output gate) with 1 global RoPE attention layer ([p. 2, Fig. 1](./qwen3.8-flash-next.pdf#page=2); [p. 4, §2.1.1](./qwen3.8-flash-next.pdf#page=4)).
- **Qwen Sparse Attention (QSA)**: At continued-pretraining time, full-attention layers are replaced by QSA, which scores context at micro-block granularity with a compressed lightweight indexer (reducing indexer cost by factor $r$), achieving **7.6× prefill** and **4.9× decode** kernel speedups at 1M context ([p. 1–2, Abstract & Efficiency](./qwen3.8-flash-next.pdf#page=2)).
- **FlashQLA Kernel**: TileLang-based fused GDN kernel delivering 2–3× forward and ~2× backward speedups over Triton ([p. 2, Efficiency](./qwen3.8-flash-next.pdf#page=2); [p. 5, §2.1.1](./qwen3.8-flash-next.pdf#page=5)).

### 2.2 Gated Residual (GR) & Off-Accelerator N-gram Embeddings
- **Gated Residual (GR)**: Widens the residual stream to 4 branches and reads through an elementwise gate, dropping branch-mixing $H_{\text{res}}$ and supporting FP8 residual state storage for decode traffic efficiency ([p. 1–2, §1 & Fig. 1](./qwen3.8-flash-next.pdf#page=2)).
- **Host-Memory N-gram Table**: A single n-gram embedding layer at Layer 2 adds 51B parameters prefetched from host memory with negligible FLOPs/latency overhead ([p. 1–2, Fig. 1](./qwen3.8-flash-next.pdf#page=2)).

### 2.3 Training Stability & Muon
- **Split-Parameter Muon**: Fused linear weights are split before orthogonalization (8 Newton–Schulz steps) so singular directions aren't mixed across unrelated sub-blocks; together with GR, the run completed without a single loss spike or clipping (`qk-clip`/`SwiGLU-clip` unnecessary), even under 4× LR stress tests ([p. 2–3, Optimization & Stability](./qwen3.8-flash-next.pdf#page=3)).

---

## 3. Base Model Benchmarks (Table 11)

| Benchmark | Category | Qwen3.8-Flash-Next-Base (125B-A6B) | Qwen3.7-Plus-Base (397B-A17B) | Source Location |
| :--- | :--- | :--- | :--- | :--- |
| MMLU | General | 90.36 | **90.43** | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| MMLU-Pro | General | **73.23** | 70.90 | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| SuperGPQA | General | **51.36** | 48.42 | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| BBH | Reasoning | **90.87** | 89.41 | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| GPQA | STEM | 51.42 | **51.52** | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| GSM8K / MATH | Math | **93.29** / 72.78 | 92.95 / **74.38** | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| EvalPlus / SWEBench-Pretrain | Coding | **78.76** / **50.99** | 78.06 / 49.24 | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |
| MGSM / MMMLU | Multilingual | **89.33** / **84.86** | 85.42 / 84.53 | [p. 23, Table 11](./qwen3.8-flash-next.pdf#page=23) |

---

## 4. Personal Reading Notes & Takeaways

- Key empirical lesson on p. 2: training loss and downstream accuracy can diverge (e.g., enlarging n-gram vocab lowers loss monotonically while downstream accuracy saturates; NoPE looks fine in pre-training but causes endless generation post-training).
