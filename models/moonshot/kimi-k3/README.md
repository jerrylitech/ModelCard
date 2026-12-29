---
id: kimi-k3
name: Kimi K3
provider: Moonshot AI
family: Kimi K3
release_date: 2026-07-23
status: active
availability: weights-and-api
license: Modified MIT
architecture: Hybrid
total_params: 2.78T
active_params: 104.2B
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
report_pdf: ./kimi-k3.pdf
sources:
  official_card: https://github.com/MoonshotAI/Kimi-K3
  paper: https://github.com/MoonshotAI/Kimi-K3/blob/main/k3_tech_report.pdf
  github: https://github.com/MoonshotAI/Kimi-K3
  huggingface: https://huggingface.co/moonshotai/Kimi-K3
  modelscope: null
last_updated: 2026-12-29
---

# Kimi K3

> **Original Report**: [kimi-k3.pdf](./kimi-k3.pdf) | **Release Date**: `2026-07` | **Availability**: `weights-and-api`
> **Links**: [GitHub (`MoonshotAI/Kimi-K3`)](https://github.com/MoonshotAI/Kimi-K3) · [Hugging Face (`moonshotai/Kimi-K3`)](https://huggingface.co/moonshotai/Kimi-K3)

Kimi K3 is Moonshot AI's native multimodal frontier MoE model with **2.78T total parameters (104.2B activated)** and a **1M-token context window**, achieving an approximate **2.5× scaling efficiency gain over Kimi K2** through Kimi Delta Attention (KDA), Attention Residuals (AttnRes), Stable LatentMoE, and Per-Head Muon ([p. 1–2, Abstract & §1](./kimi-k3.pdf#page=1); [p. 11, Fig. 7 & Table 1](./kimi-k3.pdf#page=11)).

---

## 1. Architecture & Specifications

| Attribute | Kimi K3 | vs. Kimi K2 | Source Location |
| :--- | :--- | :--- | :--- |
| **Total / Active Params** | 2.78T / 104.2B | 1.04T / 32.6B | [p. 11, Table 1](./kimi-k3.pdf#page=11) |
| **Layers & Attention** | 93 layers: 69 KDA + 24 Gated MLA (3:1 per block) | 61 MLA layers | [p. 3, Fig. 2](./kimi-k3.pdf#page=3); [p. 11, Table 1](./kimi-k3.pdf#page=11) |
| **MoE (Stable LatentMoE)** | 896 routed (16 active) + 2 shared; latent dim 3584 (0.5×) | 384 routed (8 active) + 1 shared | [p. 11, Table 1](./kimi-k3.pdf#page=11) |
| **Activation Function** | SiTU-GLU | SwiGLU | [p. 11, Table 1](./kimi-k3.pdf#page=11) |
| **Native Vision** | MoonViT-V2 (401M params, 27 layers, patch 14) | Text-only | [p. 3, §2](./kimi-k3.pdf#page=3); [p. 11, Table 1](./kimi-k3.pdf#page=11) |
| **Context Window** | 1M tokens | 128K tokens | [p. 11, Table 1](./kimi-k3.pdf#page=11) |

---

## 2. Key Technical Highlights

- **3:1 Hybrid KDA + Gated MLA**: Combines 69 Kimi Delta Attention layers with 24 Gated MLA layers for linear-cost long-context mixing without sacrificing global retrieval ([p. 2–3, §2 & Fig. 2](./kimi-k3.pdf#page=3)).
- **Attention Residuals (AttnRes)**: Learned pseudo-queries ($w$) compute attention weights ($\alpha$) over the embedding and preceding block outputs, enabling selective cross-depth information flow ([p. 3, §2 & Fig. 2](./kimi-k3.pdf#page=3)).
- **Stable LatentMoE + Quantile Balancing (QB)**: Scales to 896 experts with SiTU-GLU and Quantile Balancing for stability at extreme sparsity, plus Per-Head Muon optimization ([p. 2–3, §1–2](./kimi-k3.pdf#page=2); [p. 11, §3.3](./kimi-k3.pdf#page=11)).
- **1M-Token Agentic RL & Infrastructure**: Co-located RL with partial rollouts, external KV-cache retention, resumable microVM sandboxes, MoonEP balanced expert parallelism, and multi-teacher on-policy distillation across reasoning-effort levels ([p. 2, §1](./kimi-k3.pdf#page=2)).

---

## 3. Benchmarks (`Kimi K3 max`, Table 2)

| Benchmark | Category | Kimi K3 (max) | Claude Fable 5 (max) | GPT-5.6 Sol (max) | GLM-5.2 (max) | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| GPQA Diamond | Reasoning | 93.5 | 92.6 | **94.1** | 91.2 | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| HLE-Full (no tool / w/ tool) | Reasoning | **53.3 / 63.0** | 44.5 / 58.0 | 49.8 / 57.9 | — | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| Terminal-Bench 2.1 | Coding | 88.3 | 88.0 | **88.8** | 82.7 | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| FrontierSWE | Coding | 81.2 | **86.6** | 71.3 | 67.3 | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| SWE-Marathon | Coding | **42.0** | 35.0 | 39.0 | 13.0 | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| BrowseComp | Agentic | **91.2** | 88.0 | 90.4 | — | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| GDPval-AA v2 (Elo) | Agentic | 1686 | **1747** | 1736 | 1510 | [p. 27, Table 2](./kimi-k3.pdf#page=27) |
| CharXiv (RQ, no tool / Python) | Vision | 84.8 / 91.3 | **88.9 / 93.5** | 84.6 / 89.1 | — | [p. 27, Table 2](./kimi-k3.pdf#page=27) |

---

## 4. Personal Reading Notes & Takeaways

- Kimi K3 pushes open-weight pre-training to 2.78T-A104B while adopting three major architectural bets simultaneously (KDA, AttnRes, LatentMoE).
