---
id: hunyuan-a13b
name: Hunyuan-A13B
provider: Tencent
family: Hunyuan
release_date: 2026-09-23
status: active
availability: open-weights
license: Tencent Hunyuan Community License
architecture: MoE
total_params: 80B
active_params: 13B
context_window: 256000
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
report_pdf: ./hunyuan-a13b.pdf
sources:
  official_card: https://github.com/Tencent-Hunyuan/Hunyuan-A13B
  paper: https://arxiv.org/abs/2609.27284
  github: https://github.com/Tencent-Hunyuan/Hunyuan-A13B
  huggingface: https://huggingface.co/tencent
  modelscope: null
last_updated: 2026-12-29
---

# Hunyuan-A13B

> **Original Report**: [hunyuan-a13b.pdf](./hunyuan-a13b.pdf) | **Release Date**: `2026-09-23` (Report v1; dated `2025-06-27` in header) | **Availability**: `open-weights`
> **Links**: [arXiv:2609.27284](https://arxiv.org/abs/2609.27284) · [GitHub (`Tencent-Hunyuan/Hunyuan-A13B`)](https://github.com/Tencent-Hunyuan/Hunyuan-A13B) · [Hugging Face (`tencent`)](https://huggingface.co/tencent)

Hunyuan-A13B is Tencent's open-source fine-grained Mixture-of-Experts LLM with **80B total parameters and 13B activated parameters**, pre-trained on **20T tokens** (including 250B high-quality STEM tokens), featuring **Dual-Mode Chain-of-Thought** (`/think` vs. `/no_think`) and strong agentic tool-calling performance ([p. 1–2, Abstract & §2.1–2.2](./hunyuan-a13b.pdf#page=1); [p. 7, §3.3](./hunyuan-a13b.pdf#page=7)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Architecture** | Fine-grained MoE + GQA + SwiGLU | [p. 2–3, §2.2 & Table 1](./hunyuan-a13b.pdf#page=3) |
| **Layers / Heads** | 32 layers, 32 Q heads, 8 KV heads (GQA) | [p. 3, Table 1](./hunyuan-a13b.pdf#page=3) |
| **Experts** | 1 shared expert + 64 specialized experts (top-8 active) | [p. 2–3, §2.2 & Table 1](./hunyuan-a13b.pdf#page=3) |
| **Total / Active Params** | 80B / 13B | [p. 1, Abstract](./hunyuan-a13b.pdf#page=1) |
| **Context Window** | 256K (via NTK-aware RoPE: $\alpha=50$ at 32K, $\alpha=1000$ at 256K) | [p. 3, §2.3](./hunyuan-a13b.pdf#page=3) |
| **Vocab / Hidden / FFN** | 128K vocab / 4096 hidden / 3072 FFN hidden | [p. 3, Table 1](./hunyuan-a13b.pdf#page=3) |

---

## 2. Key Technical Highlights

- **Four-Stage Post-Training**: (1) Reasoning-oriented SFT -> (2) Reasoning-oriented GRPO RL (150K samples across Math:Code:Logic:Science = 2:2:1:1, 24K->32K context, no KL constraint, 36-language CPU sandbox) -> (3) All-Scenarios SFT -> (4) All-Scenarios RL with Generative Reward Models (GRMs) across 16 sub-topics and >30 scoring services ([p. 3–6, Fig. 1 & §3.1–3.2](./hunyuan-a13b.pdf#page=3)).
- **Dual-Mode CoT**: Unified `<think>...</think>` format controlled by `/think` (slow-thinking, default) and `/no_think` (fast-thinking with empty `<think>\n\n<think>`) ([p. 7, §3.3](./hunyuan-a13b.pdf#page=7)).
- **Inference Throughput**: Supports vLLM, SGLang, TensorRT-LLM with Auto Prefix Caching, Chunk Prefill, INT8/W8A8, and FP8 KV Cache; reaches **1,981.99 tokens/s** at batch=32 (2048 in / 14336 out, A16W16C16) ([p. 11, §4.4 & Table 7](./hunyuan-a13b.pdf#page=11)).

---

## 3. Benchmarks (Slow-Thinking Mode, Table 3 & Table 5–6)

| Benchmark | Category | Hunyuan-A13B | Qwen3-A22B | DeepSeek-R1-0120 | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AIME 2024 / 2025 | Math | **87.3** / 76.8 | 85.7 / **81.5** | 79.8 / 70 | [p. 9, Table 3](./hunyuan-a13b.pdf#page=9) |
| GPQA-Diamond | Science | 71.2 | 71.1 | **71.5** | [p. 9, Table 3](./hunyuan-a13b.pdf#page=9) |
| LiveCodeBench / FullstackBench | Coding | 63.9 / 67.8 | **70.7** / 65.6 | 65.9 / **71.6** | [p. 9, Table 3](./hunyuan-a13b.pdf#page=9) |
| BFCL v3 / τ-Bench / C³-Bench | Agentic | **78.3** / **54.7** / **63.5** | 70.8 / 44.6 / 51.7 | 56.9 / 43.8 / 55.3 | [p. 9, Table 3](./hunyuan-a13b.pdf#page=9) |
| RULER QA (Avg / 64K–128K) | Long Context | **76.7** / **73.9** | 73.0 / 66.6 | 72.0 / 65.6 | [p. 11, Table 6](./hunyuan-a13b.pdf#page=11) |

---

## 4. Personal Reading Notes & Takeaways

- Very strong efficiency-to-performance ratio for an 80B-A13B model, especially on agent tool-use (`BFCL v3` 78.3, `ComplexFuncBench` 61.2) and long-context RULER QA decay resistance.
