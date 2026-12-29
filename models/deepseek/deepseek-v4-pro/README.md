---
id: deepseek-v4-pro
name: DeepSeek-V4-Pro
provider: DeepSeek
family: DeepSeek-V4
release_date: 2026-04-26
status: active
availability: weights-and-api
license: MIT
architecture: MoE
total_params: 1.6T
active_params: 49B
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
  - agentic-tool-use
  - long-context
report_pdf: ./deepseek-v4-pro.pdf
sources:
  official_card: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
  paper: https://arxiv.org/abs/2606.19348
  github: https://github.com/deepseek-ai
  huggingface: https://huggingface.co/collections/deepseek-ai/deepseek-v4
  modelscope: null
last_updated: 2026-12-29
---

# DeepSeek-V4-Pro (and DeepSeek-V4-Flash)

> **Original Report**: [deepseek-v4-pro.pdf](./deepseek-v4-pro.pdf) | **Release Date**: `2026-04-26` | **Availability**: `weights-and-api`
> **Links**: [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · [GitHub (`deepseek-ai`)](https://github.com/deepseek-ai) · [Hugging Face (`DeepSeek-V4` Collection)](https://huggingface.co/collections/deepseek-ai/deepseek-v4)

DeepSeek-V4 introduces two MoE foundation models — **DeepSeek-V4-Pro** (1.6T total / 49B activated) and **DeepSeek-V4-Flash** (284B total / 13B activated) — natively supporting a **1M-token context window** with dramatically lower inference FLOPs and KV cache footprint ([p. 1, Abstract](./deepseek-v4-pro.pdf#page=1); [p. 4, §1](./deepseek-v4-pro.pdf#page=4)).

---

## 1. Architecture & Specifications

| Attribute | DeepSeek-V4-Pro | DeepSeek-V4-Flash | Source Location |
| :--- | :--- | :--- | :--- |
| **Architecture** | DeepSeekMoE + mHC + Hybrid CSA/HCA + MTP | DeepSeekMoE + mHC + Hybrid CSA/HCA + MTP | [p. 4, §1](./deepseek-v4-pro.pdf#page=4) |
| **Total / Active Params** | 1.6T / 49B | 284B / 13B | [p. 1, Abstract](./deepseek-v4-pro.pdf#page=1) |
| **Context Window** | 1M tokens | 1M tokens | [p. 1, Abstract](./deepseek-v4-pro.pdf#page=1) |
| **Pre-training Tokens** | 33T tokens | 32T tokens | [p. 5, §1](./deepseek-v4-pro.pdf#page=5) |
| **1M-Context Efficiency vs. V3.2** | 27% single-token FLOPs / 10% KV cache | 10% single-token FLOPs / 7% KV cache | [p. 1, Fig. 1](./deepseek-v4-pro.pdf#page=1); [p. 5, §1](./deepseek-v4-pro.pdf#page=5) |

---

## 2. Key Technical Highlights

### 2.1 Hybrid Attention (CSA + HCA) & mHC
- **Compressed Sparse Attention (CSA) + Heavily Compressed Attention (HCA)**: CSA compresses KV caches along the sequence dimension before applying DeepSeek Sparse Attention (DSA), while HCA applies heavier KV compression with dense attention ([p. 4, §1](./deepseek-v4-pro.pdf#page=4); [p. 9–13, §2.3](./deepseek-v4-pro.pdf#page=9)).
- **Manifold-Constrained Hyper-Connections (mHC)**: Replaces standard residual connections to strengthen representational capacity ([p. 4, §1](./deepseek-v4-pro.pdf#page=4); [p. 7–9, §2.2](./deepseek-v4-pro.pdf#page=7)).
- **Muon Optimizer**: Adopted for faster convergence and higher training stability ([p. 4, §1](./deepseek-v4-pro.pdf#page=4); [p. 14, §2.4](./deepseek-v4-pro.pdf#page=14)).

### 2.2 Infrastructure & Post-Training
- **Deterministic & TileLang Kernels**: Fused MoE kernel overlapping compute/communication/memory, TileLang DSL kernels, and batch-invariant deterministic kernel libraries for bitwise training-inference consistency ([p. 4, §1](./deepseek-v4-pro.pdf#page=4); [p. 15–19, §3.1–3.3](./deepseek-v4-pro.pdf#page=15)).
- **FP4 QAT & Two-Stage Post-Training**: Routed MoE experts use FP4 precision (FP4 QAT in post-training) ([p. 5, §1](./deepseek-v4-pro.pdf#page=5); [p. 33, §5.2.1](./deepseek-v4-pro.pdf#page=33)). Post-training trains domain experts via SFT + GRPO, then unifies them via **On-Policy Distillation (OPD)** with reverse KL ([p. 5, §1](./deepseek-v4-pro.pdf#page=5); [p. 28–32, §5.1](./deepseek-v4-pro.pdf#page=28)).

---

## 3. Benchmarks (`DeepSeek-V4-Pro-Max`, Table 6)

| Benchmark | Category | DS-V4-Pro-Max | Claude Opus 4.6 (Max) | GPT-5.4 (xHigh) | Gemini-3.1-Pro (High) | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MMLU-Pro (EM) | Knowledge | 87.5 | 89.1 | **91.0** | — | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| SimpleQA-Verified (Pass@1) | Knowledge | 57.9 | 36.9 | 38.1 | **75.6** | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| GPQA Diamond (Pass@1) | Reasoning | 86.2 | **90.5** | **90.1** | — | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| HLE (Pass@1) | Reasoning | 34.7 | 36.4 | 37.7 | — | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| Codeforces (Rating) | Coding | **3206** | — | 3168 | 3052 | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| SWE Verified (Resolved) | Coding Agent | 78.1 | **80.8** | 80.6 | — | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| Terminal Bench 2.0 (Acc) | Agentic | **68.5** | 65.4 | 67.9 | — | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |
| MRCR 1M (MMR) | Long Context | **76.3** | — | — | 71.7 | [p. 38, Table 6](./deepseek-v4-pro.pdf#page=38) |

---

## 4. Personal Reading Notes & Takeaways

- At 1M context, `DeepSeek-V4-Pro` uses 27% of V3.2's single-token FLOPs and 10% of its KV cache, while `MRCR 1M` hits 76.3%.
- Worth reading §2.2 (mHC), §2.3 (CSA + HCA), and §5.2.1 (FP4 QAT) side-by-side with `kimi-k3.pdf` and `glm-5.pdf`.
