---
id: claude-opus-5.6
name: Claude Opus 5.6
provider: Anthropic
family: Claude 5
release_date: 2026-12-21
status: active
availability: api-only
license: Proprietary
architecture: Unknown
total_params: null
active_params: null
context_window: 1000000
max_output_tokens: 128000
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
report_pdf: null
sources:
  official_card: https://www.anthropic.com/news
  paper: null
  github: null
  huggingface: null
  modelscope: null
last_updated: 2027-01-02
---

# Claude Opus 5.6 (and Sonnet 5.6 / Fable 5.2)

> **Original Report**: Published on [Anthropic News / System Cards](https://www.anthropic.com/news) (Web System Card; static PDF not mirrored here yet) | **Release Date**: `2026-12-21` | **Availability**: `api-only` (`Proprietary`)

Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 are Anthropic's December 21, 2026 flagship models (alongside the long-horizon **Claude Fable** tier derived from Mythos), featuring a **1M-token context window**, **128K max output**, and granular adaptive extended thinking (`low`, `medium`, `high`, `xhigh`, `max`).

---

## 1. Architecture & Specifications

| Attribute | Value | Source |
| :--- | :--- | :--- |
| **Architecture / Params** | Undisclosed | Anthropic System Card |
| **Context Window** | 1,000,000 tokens | Anthropic Release / System Card |
| **Max Output Tokens** | 128,000 tokens | Anthropic Release / System Card |
| **Reasoning** | Adaptive extended thinking (`low` / `medium` / `high` / `xhigh` / `max`) | Anthropic Release / System Card |

---

## 2. Key Technical & Safety Highlights

- **Responsible Scaling Policy (RSP) — CB-2 Threshold**: Anthropic's pre-deployment evaluations determined that Claude Opus 5.6 crosses the **CB-2** threshold for novel chemical and biological weapons production, indicating it can substitute for scarce expert-level knowledge without output mitigations.
- **Automated Classifier & Domain Fallbacks**: Deployed with automated screening classifiers for dual-use biology, cybersecurity, and cryptanalysis; triggered requests fall back to earlier Opus models (e.g., Opus 4.8 or 5.5 depending on domain/environment) or return structured API refusal categories.
- **Frontier Domain Capabilities**: Ranked #1 on Artificial Analysis Intelligence Index v5.1 at launch and top performance on FrontierCode 2.0, BenchCAD, RoboDojo Sim, Harvey LAB 2.0, and ExploitGym.

---

## 3. Personal Reading Notes & Takeaways

- Download the official PDF from [anthropic.com/news](https://www.anthropic.com/news) into `./claude-opus-5.6.pdf` and set `report_pdf: ./claude-opus-5.6.pdf` once archived locally for exact `#page=` citations.
