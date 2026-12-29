---
id: glm-5
name: GLM-5
provider: Zhipu AI
family: GLM-5
release_date: 2026-02-24
status: active
availability: weights-and-api
license: MIT
architecture: MoE
total_params: 744B
active_params: 40B
context_window: 202752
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
report_pdf: ./glm-5.pdf
sources:
  official_card: https://github.com/zai-org/GLM-5
  paper: https://arxiv.org/abs/2602.15763
  github: https://github.com/zai-org/GLM-5
  huggingface: https://huggingface.co/zai-org/GLM-5
  modelscope: null
last_updated: 2026-12-29
---

# GLM-5

> **Original Report**: [glm-5.pdf](./glm-5.pdf) | **Release Date**: `2026-02-24` | **Availability**: `weights-and-api` (`MIT`)
> **Links**: [arXiv:2602.15763](https://arxiv.org/abs/2602.15763) · [GitHub (`zai-org/GLM-5`)](https://github.com/zai-org/GLM-5) · [Hugging Face (`zai-org/GLM-5`)](https://huggingface.co/zai-org/GLM-5)

GLM-5 is Zhipu AI's **744B total / 40B active** MoE foundation model trained on **28.5T tokens**, designed to transition from "vibe coding" to **agentic engineering** by combining DeepSeek Sparse Attention (DSA), the asynchronous `slime` RL infrastructure, and on-policy cross-stage distillation ([p. 1, Abstract](./glm-5.pdf#page=1); [p. 3–4, §1–2.1](./glm-5.pdf#page=3); [p. 36, Table 10](./glm-5.pdf#page=36)).

---

## 1. Architecture & Specifications

| Attribute | GLM-5 | vs. GLM-4.5 | Source Location |
| :--- | :--- | :--- | :--- |
| **Total / Active Params** | 744B / 40B | 355B / 32B | [p. 4, §2.1](./glm-5.pdf#page=4); [p. 36, Table 10](./glm-5.pdf#page=36) |
| **Layers** | 3 dense + 75 MoE + 1 MTP (3 shared MTP in training) | 3 dense + 89 MoE + 1 MTP | [p. 5, §2.1](./glm-5.pdf#page=5); [p. 36, Table 10](./glm-5.pdf#page=36) |
| **Experts** | 256 routed (8 active) + 1 shared | 160 routed (8 active) + 1 shared | [p. 36, Table 10](./glm-5.pdf#page=36) |
| **Attention** | MLA-256 + DSA (64 attn heads, 32 indexer heads) | GQA-8 (96 Q / 8 KV) | [p. 5, §2.1](./glm-5.pdf#page=5); [p. 36, Table 10](./glm-5.pdf#page=36) |
| **Context Window** | 200K (202,752 tokens in SFT/eval) | 128K | [p. 8, §2.3](./glm-5.pdf#page=8); [p. 11, §3.1](./glm-5.pdf#page=11) |
| **Training Budget** | 28.5T tokens (27T pretrain + 1.55T mid-train + 20B DSA) | — | [p. 3–4, Fig. 5 & §2](./glm-5.pdf#page=3) |

---

## 2. Key Technical Highlights

- **Muon Split & MLA-256**: Splits up-projection matrices per attention head before Muon matrix orthogonalization to close MLA's quality gap vs. GQA-8 without logit clipping; increases head dim to 256 (reducing heads by 1/3) to lower decoding compute ([p. 4–5, §2.1 & Table 1](./glm-5.pdf#page=5)).
- **DSA Continued Pre-Training**: Adapts MLA to DeepSeek Sparse Attention via 1,000-step warmup + 20B-token sparse adaptation, cutting long-context attention compute by 1.5–2×; uses deterministic `torch.topk` during RL to prevent indexer training-inference mismatch ([p. 5–6, §2.1.1](./glm-5.pdf#page=6); [p. 12, §3.2](./glm-5.pdf#page=12)).
- **Asynchronous Agentic RL (`slime`)**: Decouples rollout and trainer via a Multi-Task Rollout Orchestrator, Token-in-Token-out (TITO) gateway, Direct Double-sided Importance Sampling, DP-aware routing, and PD disaggregation across >10K verifiable SWE/terminal environments ([p. 12–17, §3.3, §3.6, §4.1–4.2](./glm-5.pdf#page=16)).
- **On-Policy Cross-Stage Distillation & Chinese GPU Stack**: Recovers skills across Reasoning/Agentic/General RL stages via on-policy distillation ([p. 13–14, §3.5](./glm-5.pdf#page=13)); full-stack adapted (W4A8 mixed quantization + fused kernels) to 7 Chinese chip platforms including Huawei Ascend ([p. 21–22, §5](./glm-5.pdf#page=21)).

---

## 3. Benchmarks (Table 7 & Table 8)

| Benchmark | Category | GLM-5 | DeepSeek-V3.2 | Kimi-K2.5 | Claude Opus 4.5 | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| HLE / HLE (w/ Tools) | Reasoning | 30.5 / 50.4 | 25.1 / 40.8 | 31.5 / **51.8** | 28.4 / 43.4* | [p. 23, Table 7](./glm-5.pdf#page=23) |
| AIME 2026 I / GPQA-Diamond | Math / Science | 92.7 / 86.0 | 92.7 / 82.4 | 92.5 / **87.6** | **93.3** / 87.0 | [p. 23, Table 7](./glm-5.pdf#page=23) |
| SWE-bench Verified / Multilingual | Coding | 77.8 / 73.3 | 73.1 / 70.2 | 76.8 / 73.0 | **80.9** / **77.5** | [p. 23, Table 7](./glm-5.pdf#page=23) |
| Terminal-Bench 2.0 (Terminus-2) | Coding Agent | 56.2 (60.7†) | 39.3 | 50.8 | **59.3** | [p. 23, Table 7](./glm-5.pdf#page=23) |
| BrowseComp (w/ Context Manage) | Search Agent | **75.9** | 67.6 | 74.9 | 57.8 | [p. 23, Table 7](./glm-5.pdf#page=23) |
| Vending-Bench 2 | Long-Horizon | $4,432 | $1,034 | $1,198 | **$4,967** | [p. 23, Table 7](./glm-5.pdf#page=23) |

---

## 4. Personal Reading Notes & Takeaways

- Section 4.1.2 (TITO gateway + Direct Double-sided IS + DP-aware routing) and Section 5 (W4A8 on Ascend 800T A3) are goldmines for production RL and inference systems engineering.
