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
  - multimodal-understanding
report_pdf: null
sources:
  official_card: https://www.anthropic.com/news
  paper: null
  github: null
  huggingface: null
  modelscope: null
last_updated: 2026-12-29
---

# Claude Opus 5.6 (and Sonnet 5.6)

> **Original Report**: Published on [Anthropic News / System Cards](https://www.anthropic.com/news) (Web System Card; static PDF not mirrored here yet) | **Release Date**: `2026-12-21` | **Availability**: `api-only` (`Proprietary`)

Claude Opus 5.6 and Claude Sonnet 5.6 are Anthropic's December 2026 frontier models, documented in a joint System Card covering Responsible Scaling Policy (RSP) evaluations, dual-use safeguards, and domain benchmarks across agentic coding, CAD, robotics simulation, and legal workflows.

---

## 1. Architecture & Specifications

| Attribute | Value | Source |
| :--- | :--- | :--- |
| **Architecture** | Undisclosed | Anthropic System Card |
| **Total / Active Params** | Undisclosed | Anthropic System Card |
| **Context Window** | Undisclosed in summary | Anthropic System Card |
| **Modalities** | Text & Image input, Text output | Anthropic System Card |

---

## 2. Key Technical Highlights

- **Responsible Scaling Policy (RSP) — CB-2 Threshold**: Anthropic's pre-deployment evaluations determined that Claude Opus 5.6 crosses the **CB-2** threshold for novel chemical and biological weapons production, indicating it can substitute for scarce expert-level knowledge without safeguards.
- **Automated Classifier & Domain Fallbacks**: Deployed with automated screening classifiers for dual-use biology, cybersecurity, and cryptanalysis; triggered requests are routed to fallback models (e.g., Opus 5.6 falling back to Opus 4.8 or Opus 5 depending on domain).
- **Frontier Domain Capabilities**: Evaluated on scientific research, legal workflows (Harvey LAB 2.0), computer-aided design (BenchCAD), simulated robotics (RoboDojo Sim), and agentic coding (FrontierCode 2.0).

---

## 3. Benchmarks

*Pending local PDF archival for exact table/page transcription.*

---

## 4. Safety, Alignment & Limitations

- **RSP Safeguards**: CB-2 mitigations rely on real-time dual-use classifiers and domain-specific model fallbacks.

---

## 5. Personal Reading Notes & Takeaways

- Download the official PDF from [anthropic.com/news](https://www.anthropic.com/news) into `./claude-opus-5.6.pdf` and update `report_pdf: ./claude-opus-5.6.pdf` once archived locally for exact `#page=` citations.
