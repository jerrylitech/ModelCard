---
id: grok-4.7
name: Grok 4.7
provider: xAI
family: Grok 4
release_date: 2026-09-21
status: active
availability: api-only
license: Proprietary
architecture: Unknown
total_params: null
active_params: null
context_window: 500000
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
report_pdf: ./grok-4.7-training-summary.pdf
sources:
  official_card: https://media.x.ai/v1/website/public-summary-of-training-content-for-grok-4.7-ccaa1b02.pdf
  paper: null
  github: null
  huggingface: null
  modelscope: null
last_updated: 2026-12-29
---

# Grok 4.7

> **Original Report**: [grok-4.7-training-summary.pdf](./grok-4.7-training-summary.pdf) (see also [Grok 4.1 Model Card](../grok-4.1/grok-4.1.pdf)) | **Release Date**: `2026-09-21` | **Availability**: `api-only` (`Proprietary`)
> **Links**: [Training Content Summary PDF](https://media.x.ai/v1/website/public-summary-of-training-content-for-grok-4.7-ccaa1b02.pdf) · [xAI](https://x.ai)

Grok 4.7 (published by SpaceXAI LLC, formerly xAI LLC) is the September 2026 flagship Grok 4 release for long-horizon agentic coding, knowledge work, and multimodal understanding ([p. 1, §1.1–1.2](./grok-4.7-training-summary.pdf#page=1)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source |
| :--- | :--- | :--- |
| **Provider Entity** | SpaceXAI LLC (formerly xAI LLC) | [p. 1, §1.1](./grok-4.7-training-summary.pdf#page=1) |
| **Release Date** | 2026-09-21 | [p. 1, §1.2](./grok-4.7-training-summary.pdf#page=1) |
| **Context Window** | 500,000 tokens | xAI API / Release Docs |
| **Reasoning Effort** | Configurable (`low`, `medium`, `high`, `xhigh`) | xAI API Docs |
| **Data Collection Cutoff** | No later than August 2026 | [p. 2, §1.3](./grok-4.7-training-summary.pdf#page=2) |

---

## 2. Key Technical Highlights (from Training Content Summary)

### 2.1 Training Data Scale & Modalities
- **Text (>10T tokens)**: Diverse corpus of scientific text, legal/official documents, X posts, source code, and **anonymized Cursor workflow data**, plus public datasets (Common Corpus / Pleias, OpenAlex metadata, Crossref metadata) ([p. 1–2, §1.3, §2.1](./grok-4.7-training-summary.pdf#page=1)).
- **Multimodal (>1B images, >1M hours audio, >1M hours video)**: Trained on large-scale image, audio, and audiovisual corpora for multimodal understanding with text output ([p. 1–2, §1.3](./grok-4.7-training-summary.pdf#page=2)).

### 2.2 Synthetic Data & Agentic RL
- **Self-Generated SFT & RL**: Grok 4.6 generated SFT trajectories across reasoning efforts, agent harnesses, STEM, software engineering, and knowledge work (with model-based screening), alongside agentic RL in purpose-built environments for **kernel optimization, web development, and CAD** ([p. 5, §2.5](./grok-4.7-training-summary.pdf#page=5)).

---

## 3. Safety & Governance Notes

- **TDM & Opt-Outs**: Not a signatory to the EU GPAI Code of Practice, but honors X user opt-outs, web crawler opt-out instructions, and excludes USTR Notorious Markets domains ([p. 4, §2.3](./grok-4.7-training-summary.pdf#page=4); [p. 6, §3.1](./grok-4.7-training-summary.pdf#page=6)).
- **Prior Safety Baseline**: Detailed RMF safety evaluations (Abuse Potential, MASK Deception, Sycophancy, WMDP/VCT/CyBench Dual-Use) are archived in [grok-4.1.pdf](../grok-4.1/grok-4.1.pdf).

---

## 5. Personal Reading Notes & Takeaways

- Notable disclosure in the EU AI Act training summary: explicit use of anonymized Cursor workflow data and Grok 4.6-generated synthetic trajectories for kernel optimization, web dev, and CAD RL.
