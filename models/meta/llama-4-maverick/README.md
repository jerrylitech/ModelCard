---
id: llama-4-maverick
name: Llama 4 Maverick (17Bx128E)
provider: Meta
family: Llama 4
release_date: 2025-04-05
status: active
availability: open-weights
license: Llama 4 Community License
architecture: MoE
total_params: 400B
active_params: 17B
context_window: 1000000
max_output_tokens: null
modalities:
  input:
    - text
    - image
  output:
    - text
capabilities:
  - multimodal-understanding
  - coding
  - multilingual
  - long-context
report_pdf: null
sources:
  official_card: https://github.com/meta-llama/llama-models/blob/main/models/llama4/MODEL_CARD.md
  paper: null
  github: https://github.com/meta-llama/llama-models
  huggingface: https://huggingface.co/meta-llama
  modelscope: null
last_updated: 2026-12-29
---

# Llama 4 Maverick (17Bx128E) & Scout (17Bx16E)

> **Original Model Card**: [MODEL_CARD.md](./MODEL_CARD.md) (Meta publishes its official model card as Markdown rather than PDF) | **Release Date**: `2025-04-05` | **Availability**: `open-weights` (`Llama 4 Community License`)
> **Links**: [GitHub (`meta-llama/llama-models`)](https://github.com/meta-llama/llama-models) · [Hugging Face (`meta-llama`)](https://huggingface.co/meta-llama)

Llama 4 marks Meta's transition from dense models to natively multimodal (early fusion) Mixture-of-Experts (MoE) architectures, launching with **Llama 4 Maverick** (400B total / 17B active, 128 experts, 1M context) and **Llama 4 Scout** (109B total / 17B active, 16 experts, 10M context) ([MODEL_CARD.md](./MODEL_CARD.md#L1-L40)).

---

## 1. Architecture & Specifications

| Attribute | Llama 4 Maverick | Llama 4 Scout | Source |
| :--- | :--- | :--- | :--- |
| **Architecture** | MoE + Early-Fusion Multimodality | MoE + Early-Fusion Multimodality | [MODEL_CARD.md](./MODEL_CARD.md#L11) |
| **Total / Active Params** | 400B / 17B (128 experts) | 109B / 17B (16 experts) | [MODEL_CARD.md](./MODEL_CARD.md#L28-L39) |
| **Context Window** | 1M tokens | 10M tokens | [MODEL_CARD.md](./MODEL_CARD.md#L28-L39) |
| **Pretraining Tokens** | ~22T tokens | ~40T tokens | [MODEL_CARD.md](./MODEL_CARD.md#L28-L39) |
| **Knowledge Cutoff** | August 2024 | August 2024 | [MODEL_CARD.md](./MODEL_CARD.md#L28-L39) |
| **Supported Languages** | 12 supported (200 in pretraining) | 12 supported (200 in pretraining) | [MODEL_CARD.md](./MODEL_CARD.md#L42-L54) |

---

## 2. Key Technical Highlights

- **Early-Fusion Native Multimodality**: Integrates text and up to 5 input images natively in an auto-regressive MoE backbone ([MODEL_CARD.md](./MODEL_CARD.md#L11)).
- **Deployment & Quantization**: Scout (BF16) fits on a single H100 GPU with on-the-fly INT4 quantization; Maverick is released in BF16 and FP8 (fits on a single H100 DGX host) ([MODEL_CARD.md](./MODEL_CARD.md#L281-L283)).
- **Training Compute**: Combined pretraining used 7.38M H100-80GB GPU hours (Scout 5.0M, Maverick 2.38M) with 0 market-based CO2eq emissions ([MODEL_CARD.md](./MODEL_CARD.md#L64-L88)).

---

## 3. Benchmarks (Instruction-Tuned BF16)

| Benchmark | Category | Maverick | Scout | Source |
| :--- | :--- | :--- | :--- | :--- |
| MMLU-Pro (0-shot) | Reasoning & Knowledge | **80.5** | 74.3 | [MODEL_CARD.md](./MODEL_CARD.md#L236-L246) |
| GPQA Diamond (0-shot) | Reasoning & Knowledge | **69.8** | 57.2 | [MODEL_CARD.md](./MODEL_CARD.md#L247-L256) |
| LiveCodeBench (0-shot, pass@1) | Coding | **43.4** | 32.8 | [MODEL_CARD.md](./MODEL_CARD.md#L224-L235) |
| MMMU / MMMU-Pro (0-shot) | Image Reasoning | **73.4** / **59.6** | 69.4 / 52.2 | [MODEL_CARD.md](./MODEL_CARD.md#L171-L190) |
| ChartQA / DocVQA (0-shot) | Image Understanding | **90.0** / **94.4** | 88.8 / **94.4** | [MODEL_CARD.md](./MODEL_CARD.md#L202-L223) |
| MGSM (0-shot) | Multilingual | **92.3** | 90.6 | [MODEL_CARD.md](./MODEL_CARD.md#L257-L266) |

---

## 4. Safety, Alignment & Limitations

- **Steerable Non-Preachy Tone**: Safety fine-tuning specifically targets reducing false refusals on benign/borderline prompts and eliminating moralizing language ([MODEL_CARD.md](./MODEL_CARD.md#L300-L321)).
- **System Protections**: Paired with open-source Llama Guard 3, Prompt Guard, Code Shield (`meta-llama/PurpleLlama`), and evaluated for CBRNE, Child Safety, and Cyber enablement ([MODEL_CARD.md](./MODEL_CARD.md#L341-L369)).
