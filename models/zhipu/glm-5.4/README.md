---
id: glm-5.4
name: GLM-5.4
provider: Zhipu AI
family: GLM-5
release_date: 2026-12-01
status: active
availability: api-only
license: Proprietary
architecture: Hybrid
total_params: 754B
active_params: 40B
context_window: 1000000
max_output_tokens: 131072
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
report_pdf: null
sources:
  official_card: https://z.ai
  paper: null
  github: https://github.com/zai-org/GLM-5
  huggingface: https://huggingface.co/zai-org/GLM-5.3
  modelscope: null
last_updated: 2027-01-02
---

# GLM-5.4 (Latest Zhipu AI / Z.ai Flagship)

> **Original Report**: Web/API release on [Z.ai](https://z.ai) (no standalone PDF published yet; see [GLM-5.2 / IndexCache](../glm-5.2/README.md), [GLM-5 Report](../glm-5/glm-5.pdf), and [GLM-5.3 HF Model Card](./GLM-5.3_HF_MODEL_CARD.md) for the latest open-weights lineage) | **Availability**: `api-only` (`Proprietary`, progressive commercial/research rollout)
> **Links**: [Z.ai Platform](https://z.ai) · [GitHub (`zai-org/GLM-5`)](https://github.com/zai-org/GLM-5) · [Hugging Face (`zai-org/GLM-5.3`)](https://huggingface.co/zai-org/GLM-5.3)

GLM-5.4 is Zhipu AI (Z.ai)'s latest flagship multimodal and agentic model, introducing a **Loop Transformer** architecture (~754B total / 40B active parameters, **1M-token context window**, **128K max output**) designed for multi-step reasoning, agentic software engineering, and "generalized coding" (extending into 3D design, simulation, and automated system architectures).

---

## 1. Architecture & Specifications

| Attribute | Value | Source |
| :--- | :--- | :--- |
| **Architecture** | **Loop Transformer** (loops a shared 28-layer block twice per forward pass) | Z.ai / Provider Docs |
| **Total / Active Params** | ~754B / 40B | Z.ai / Provider Docs |
| **Context Window** | 1,000,000 tokens | Z.ai / Provider Docs |
| **Max Output Tokens** | 128K (131,072) tokens | Z.ai / Provider Docs |
| **Modalities** | Text, Image, Video -> Text | Z.ai / Provider Docs |
| **Latest Open-Weights Sibling** | `zai-org/GLM-5.3` (744B-A40B) & `zai-org/GLM-5.3-Flash` (320B-A18B) | [GLM-5.3 HF Card](./GLM-5.3_HF_MODEL_CARD.md) |

---

## 2. Key Technical Highlights

- **Loop Transformer**: Instead of purely scaling raw parameter count, GLM-5.4 loops a shared 28-layer block twice per forward pass to increase effective reasoning depth for mathematics and code without proportional parameter growth.
- **Generalized Coding & Multimodality**: Native text, image, and video inputs with tool calling and configurable reasoning effort levels, targeting end-to-end software engineering, 3D design, and simulation workflows.
- **API & Ecosystem Availability**: Served on Z.ai (`api.z.ai`), ZCode, OpenRouter, Baseten, Nebius, and DeepInfra; open-weights checkpoints for the preceding `GLM-5.3` / `GLM-5.3-Flash` releases are hosted on `zai-org` on Hugging Face.
