---
id: model-slug
name: Model Display Name
provider: ProviderName
family: ModelFamily
release_date: YYYY-MM-DD
status: active                  # active | deprecated | preview
availability: open-weights      # open-weights | api-only | weights-and-api
license: Apache-2.0             # Proprietary for closed models
architecture: MoE               # Dense | MoE | Hybrid | Unknown
total_params: null              # e.g. "671B" or null if undisclosed
active_params: null             # e.g. "37B" or null if Dense/undisclosed
context_window: 128000          # integer tokens
max_output_tokens: null         # integer tokens or null
modalities:
  input:
    - text
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
report_pdf: ./model-slug.pdf
sources:
  official_card: https://...
  paper: https://...
  github: null                  # e.g. https://github.com/...
  huggingface: null             # e.g. https://huggingface.co/...
  modelscope: null              # optional
last_updated: YYYY-MM-DD
---

# Model Display Name

> **Original Report**: [model-slug.pdf](./model-slug.pdf) | **Release Date**: `YYYY-MM-DD` | **Availability**: `open-weights` (`Apache-2.0`)
> **Links**: [Official Page](https://...) · [arXiv / Paper](https://...) · [GitHub](https://...) · [Hugging Face](https://...)

One-paragraph executive summary of the model's positioning, primary breakthrough, and intended use cases.

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Architecture** | e.g., MoE / Dense | [p. X, §Y](./model-slug.pdf#page=X) |
| **Total / Active Params** | e.g., 671B / 37B (or Undisclosed) | [p. X, Table Y](./model-slug.pdf#page=X) |
| **Context Window** | e.g., 128K | [p. X, §Y](./model-slug.pdf#page=X) |
| **Attention / Norm / PosEnc** | e.g., MLA, RMSNorm, RoPE | [p. X, §Y](./model-slug.pdf#page=X) |
| **Knowledge Cutoff** | YYYY-MM (or Undisclosed) | [p. X, §Y](./model-slug.pdf#page=X) |

---

## 2. Key Technical Highlights

### 2.1 Architecture Innovations
- **Highlight 1**: Concise technical explanation of what changed and why it matters. ([p. X, §Y.Z, Fig. W](./model-slug.pdf#page=X))

### 2.2 Pre-training & Data
- **Data Scale & Mix**: ... ([p. X, §Y.Z](./model-slug.pdf#page=X))
- **Optimizer / Precision / Stability**: ... ([p. X, §Y.Z](./model-slug.pdf#page=X))

### 2.3 Post-training, RL & Reasoning
- **SFT / RL / Verifier Recipe**: ... ([p. X, §Y.Z, Fig. W](./model-slug.pdf#page=X))
- **Reward Shaping / Scaling Insights**: ... ([p. X, §Y.Z](./model-slug.pdf#page=X))

### 2.4 Inference & Systems Engineering
- **Throughput / Quantization / Context Caching**: ... ([p. X, §Y.Z](./model-slug.pdf#page=X))

---

## 3. Benchmarks

> Note all evaluation conditions (Pass@1, CoT/Thinking budget, zero-shot vs. few-shot).

| Benchmark | Category | Score | Notes / Eval Setting | Source Location |
| :--- | :--- | :--- | :--- | :--- |
| MMLU-Pro | General | — | Pass@1 | [p. X, Table Y](./model-slug.pdf#page=X) |
| GPQA Diamond | Science | — | Pass@1 | [p. X, Table Y](./model-slug.pdf#page=X) |
| AIME 2025 | Math | — | Pass@1 | [p. X, Table Y](./model-slug.pdf#page=X) |
| SWE-bench Verified | Coding / Agent | — | Agentless / Scaffold | [p. X, Table Y](./model-slug.pdf#page=X) |

---

## 4. Safety, Alignment & Limitations

- **Safety Evaluation**: ... ([p. X, §Y](./model-slug.pdf#page=X))
- **Known Limitations**: ... ([p. X, §Y](./model-slug.pdf#page=X))

---

## 5. Personal Reading Notes & Takeaways

- Key takeaways, open questions, or comparisons with peer models.
