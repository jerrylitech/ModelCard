---
id: glm-5.2
name: GLM-5.2
provider: Zhipu AI
family: GLM-5
release_date: 2026-06-16
status: active
availability: weights-and-api
license: MIT
architecture: MoE
total_params: 744B
active_params: 40B
context_window: 1000000
max_output_tokens: 131072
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
report_pdf: ./indexcache-glm-5.2.pdf
sources:
  official_card: https://huggingface.co/zai-org/GLM-5.2
  paper: https://arxiv.org/abs/2603.12201
  github: https://github.com/zai-org/GLM-5
  huggingface: https://huggingface.co/zai-org/GLM-5.2
  modelscope: null
last_updated: 2027-01-02
---

# GLM-5.2 (and IndexCache / IndexShare)

> **Original Reports**: [indexcache-glm-5.2.pdf](./indexcache-glm-5.2.pdf) (arXiv:2603.12201) · [HF_MODEL_CARD.md](./HF_MODEL_CARD.md) · [GLM-5 Report](../glm-5/glm-5.pdf) | **Release Date**: `2026-06` | **Availability**: `weights-and-api` (`MIT`)
> **Links**: [Hugging Face (`zai-org/GLM-5.2`)](https://huggingface.co/zai-org/GLM-5.2) · [GitHub (`zai-org/GLM-5`)](https://github.com/zai-org/GLM-5) · [Blog](https://z.ai/blog/glm-5.2)

GLM-5.2 extends the GLM-5 family to a **solid 1M-token context window** for long-horizon coding and agentic engineering, introducing **IndexShare** (from `IndexCache`, arXiv:2603.12201) to reuse the same sparse-attention indexer across every 4 layers (**2.9× per-token FLOPs reduction at 1M context**) and an upgraded MTP layer (+20% acceptance length) ([HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L30-L36); [p. 1–3, Abstract & §1](./indexcache-glm-5.2.pdf#page=1)). *(Note: `zai-org/GLM-5.3-BF16` is also tagged as `new_version` on Hugging Face.)*

---

## 1. Key Technical Highlights

- **IndexCache / IndexShare (`arXiv:2603.12201`)**: Adjacent DSA layers share 70–100% of their Top-$k$ token selections; IndexShare reuses one retained indexer across every 4 sparse attention layers, eliminating 75% of $O(L^2)$ indexer compute and cutting per-token FLOPs by **2.9× at 1M context** ([HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L34); [p. 1–3, Abstract & Fig. 2](./indexcache-glm-5.2.pdf#page=3)).
- **Speculative Decoding & Flexible Effort**: Upgraded MTP layer increases speculative acceptance length by up to 20%, paired with configurable thinking effort levels ([HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L33-L34)).

---

## 2. Benchmarks (`HF_MODEL_CARD.md`)

| Benchmark | Category | GLM-5.2 | GLM-5.1 | DeepSeek-V4-Pro | MiniMax M3 | Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HLE / HLE (w/ Tools) | Reasoning | **40.5** / **54.7** | 31 / 52.3 | 37.7 / 48.2 | 37 / — | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L44-L45) |
| AIME 2026 / GPQA-Diamond | Math / Science | **99.2** / 91.2 | 95.3 / 86.2 | 94.6 / 90.1 | — / **93** | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L47-L51) |
| SWE-bench Pro / NL2Repo | Coding | **62.1** / **48.9** | 58.4 / 42.7 | 55.4 / 35.5 | 59 / 42.1 | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L53-L54) |
| Terminal Bench 2.1 (Terminus-2) | Coding Agent | **81.0** (82.7 best) | 63.5 (69) | 64 | 65 | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L57-L58) |
| FrontierSWE (Dominance) | Coding Agent | **74.4** | 30.5 | 29.0 | — | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L59) |
| MCP-Atlas (Public Set) | Agentic | **76.8** | 71.8 | 73.6 | 74.2 | [HF_MODEL_CARD.md](./HF_MODEL_CARD.md#L63) |
