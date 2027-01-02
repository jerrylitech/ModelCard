---
id: gpt-6.3-astra
name: GPT-6.3 Astra
provider: OpenAI
family: GPT-6
release_date: 2026-11-01
status: active
availability: api-only
license: Proprietary
architecture: Unknown
total_params: null
active_params: null
context_window: null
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
  - cybersecurity
  - multimodal-understanding
report_pdf: null
sources:
  official_card: https://openai.com
  paper: null
  github: https://github.com/openai/preparedness
  huggingface: null
  modelscope: null
last_updated: 2027-01-02
---

# GPT-6.3 Astra (GPT-6 Series)

> **Original Report**: Published on OpenAI's dynamic Deployment Safety Hub (web-only; no static PDF on `cdn.openai.com` — see [GPT-5 System Card PDF](../gpt-5/gpt-5.pdf) for the latest static PDF) | **Availability**: `api-only` (`Proprietary`)
> **Links**: [OpenAI](https://openai.com) · [OpenAI Preparedness GitHub](https://github.com/openai/preparedness)

GPT-6.3 Astra is OpenAI's latest frontier reasoning model in the GPT-6 series (alongside GPT-6.2 / GPT-6.1 Terra, Sol, Luna), notable for crossing OpenAI's **Critical** Preparedness threshold in Cybersecurity and **High** threshold in Biological & Chemical capabilities.

---

## 1. Key Technical & Safety Highlights (from Deployment Safety Hub)

- **Cybersecurity (Critical Threshold)**: GPT-6 Astra / GPT-6.3 Astra crossed OpenAI's Critical threshold for cybersecurity, demonstrating autonomous discovery of previously unknown vulnerabilities and end-to-end exploit generation (with GPT-6.3 showing higher success rates on recent browser/system CVEs than GPT-6.2).
- **Biological & Chemical + AI Self-Improvement (High Threshold)**: Met High thresholds for dual-use bio/chem workflows and autonomous code optimization / AI R&D assistance.
- **Controlled Internal & External Deployment**: Enforces universal trajectory & CoT monitoring, checkpoint encryption, internal gating, and dynamic refusal boundary tightening in high-risk contexts.
