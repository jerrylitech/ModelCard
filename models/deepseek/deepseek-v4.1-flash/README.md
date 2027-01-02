---
id: deepseek-v4.1-flash
name: DeepSeek-V4.1-Flash
provider: DeepSeek
family: DeepSeek-V4.1
release_date: 2026-12-14
status: active
availability: weights-and-api
license: MIT
architecture: MoE
total_params: 552B
active_params: 16B (decode) / 8B (prefill)
context_window: 1000000
max_output_tokens: null
modalities:
  input:
    - text
    - image
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
  - multimodal-understanding
  - long-context
  - cybersecurity
report_pdf: ./deepseek-v4.1-flash.pdf
sources:
  official_card: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
  paper: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf
  github: https://github.com/deepseek-ai
  huggingface: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
  modelscope: null
last_updated: 2027-01-02
---

# DeepSeek-V4.1-Flash

> **Original Report**: [deepseek-v4.1-flash.pdf](./deepseek-v4.1-flash.pdf) | **Release Date**: `2026-12` | **Availability**: `weights-and-api`
> **Links**: [Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash`)](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) · [GitHub (`deepseek-ai`)](https://github.com/deepseek-ai)

DeepSeek-V4.1-Flash is a **552B-backbone multimodal MoE** model supporting **1M-token contexts**, pre-trained on **45T multimodal tokens**, built around a **Causal Encoder-Decoder (CED)** architecture (**8B active during prefill, 16B active during decode**) and **Compressed Sparse Attention 2 (CSA2)** + **FP4 KV caching** to shrink global KV cache to **890 bytes/token** (~1/4 of DeepSeek-V4-Flash) ([p. 1, Abstract & Fig. 1](./deepseek-v4.1-flash.pdf#page=1); [p. 4–6, §1](./deepseek-v4.1-flash.pdf#page=4)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Architecture** | Causal Encoder-Decoder (CED) MoE + pure CSA2 + SWA + Single-Pass mHC + Engram + DSpark | [p. 4–5, §1](./deepseek-v4.1-flash.pdf#page=4) |
| **Total / Active Params** | 552B backbone / **8B prefill** & **16B decode** | [p. 1, Abstract](./deepseek-v4.1-flash.pdf#page=1) |
| **Global KV Cache Footprint** | **890 bytes/token** in HBM (~1/4 of V4-Flash, ~437× smaller than V1) | [p. 1, Abstract & Fig. 1b](./deepseek-v4.1-flash.pdf#page=1) |
| **Persistent KV Cache Footprint** | ~1/8 of V4-Flash via **SWA Bounded Replay** | [p. 1, Abstract](./deepseek-v4.1-flash.pdf#page=1); [p. 5, §1](./deepseek-v4.1-flash.pdf#page=5) |
| **Context Window / Pretrain** | 1M tokens / 45T multimodal tokens (64K sparse from scratch, no dense warmup) | [p. 6, §1](./deepseek-v4.1-flash.pdf#page=6) |

---

## 2. Key Technical Highlights

- **Causal Encoder-Decoder (CED)**: Decoder global KV is projected from final encoder hidden states, halving active parameters during input-heavy agentic prefills (8B vs. 16B) ([p. 4, §1](./deepseek-v4.1-flash.pdf#page=4); [p. 9, §2.2](./deepseek-v4.1-flash.pdf#page=9)).
- **CSA2 (Cross-Layer KV & Index Reuse) + FP4 KV Cache**: Pure CSA2 assigns layers to *Full*, *Reindex* (reuses global KV/indexer K, fresh Q), or *Reuse* (reuses both global KV and Top-K indices, running in 15 prefill / 11 decode kernels) combined with FP4 global KV caching ([p. 4–6, §1](./deepseek-v4.1-flash.pdf#page=4); [p. 9–11, §2.3](./deepseek-v4.1-flash.pdf#page=9)).
- **SWA Bounded Replay**: Reconstructs local SWA KV states by replaying only the most recent $n_{\text{win}}$ tokens instead of persisting SWA KV caches to SSD ([p. 5, §1](./deepseek-v4.1-flash.pdf#page=5); [p. 20, §3.2.2](./deepseek-v4.1-flash.pdf#page=20)).
- **Streamlined Backbone**: Upgrades mHC to **Single-Pass mHC** (`Mega-mHC` kernel halving activation traffic), adds **Engram** conditional memory, and introduces **DSpark** semi-autoregressive speculative decoding — keeping 1M-context single-token Decode FLOPs within +25% of 4K ([p. 5, §1 & Fig. 2](./deepseek-v4.1-flash.pdf#page=5)).

---

## 3. Benchmarks (`Max` Reasoning Effort, Table 3)

| Benchmark | Category | DS-V4.1-Flash | DS-V4-Pro | Kimi K3 | GLM-5.3 | Opus-5 | GPT-5.6 Sol | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GPQA Diamond (Pass@1) | Reasoning | 90.9 | 92.4 | 92.9 | 88.1 | 93.4 | **94.1** | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| Codeforces (Rating) | Coding | **3471** | 3348 | — | — | — | — | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| MathArena Apex (Pass@1) | Math | **65.6** | 65.3 | **65.6** | — | — | — | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| Terminal-Bench 2.1 (Pass@1) | Agentic | **90.6** | 87.9 | 88.3 | 88.2 | 89.1 | 88.8 | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| DeepSWE v1.1 (Resolved) | Code Agent | **74.2** | 62.7 | 67.5 | 66.9 | 74.0 | 73.0 | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| Automation-Bench (Pass@1) | Agentic | **54.8** | 43.2 | 45.8 | 46.7 | 50.3 | — | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| Agents' Last Exam (Pass@1) | Agentic | **31.8** | 25.7 | 26.7 | 27.6 | 28.6 | — | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
| SEC-Bench Pro (Pass@1) | Cybersecurity | **78.9** | 56.4 | — | — | — | 74.3 | [p. 33, Table 3](./deepseek-v4.1-flash.pdf#page=33) |
