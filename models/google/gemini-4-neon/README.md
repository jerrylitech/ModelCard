---
id: gemini-4-neon
name: Gemini 4 Neon
provider: Google
family: Gemini 4
release_date: 2026-11-01
status: active
availability: api-only
license: Proprietary
architecture: Unknown
total_params: null
active_params: null
context_window: 1000000
max_output_tokens: 65536
modalities:
  input:
    - text
    - image
    - audio
    - video
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
  - multimodal-understanding
  - long-context
  - cybersecurity
report_pdf: ./gemini-4-neon.pdf
sources:
  official_card: https://deepmind.google/models/model-cards/
  paper: null
  github: null
  huggingface: null
  modelscope: null
last_updated: 2026-12-29
---

# Gemini 4 Neon

> **Original Report**: [gemini-4-neon.pdf](./gemini-4-neon.pdf) | **Release Date**: `2026-11` | **Availability**: `api-only` (`Proprietary`)
> **Links**: [Google DeepMind Model Cards](https://deepmind.google/models/model-cards/)

Gemini 4 Neon is Google DeepMind's November 2026 model adapted from Gemini 4 Carbon, positioned between Carbon (hardest long-horizon projects) and Hydrogen (fast everyday execution) to deliver frontier-level reasoning for complex coding, analytical reasoning, and high-frequency enterprise workflows ([p. 2, Model Information](./gemini-4-neon.pdf#page=2)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Model Dependencies** | Adapted from Gemini 4 Carbon | [p. 2, Model Information](./gemini-4-neon.pdf#page=2) |
| **Architecture / Params** | Undisclosed (see Gemini 4 Carbon card) | [p. 3, Architecture](./gemini-4-neon.pdf#page=3) |
| **Context Window** | 1M unified input-output token context window | [p. 2, Inputs/Outputs](./gemini-4-neon.pdf#page=2) |
| **Max Output Tokens** | 64K default synchronous / up to 1M via background long decode | [p. 2, Outputs](./gemini-4-neon.pdf#page=2) |
| **Modalities** | Text, Image, Audio, Video -> Text | [p. 2, Inputs](./gemini-4-neon.pdf#page=2) |
| **Knowledge Cutoff** | March 2026 | [p. 6, Known Limitations](./gemini-4-neon.pdf#page=6) |
| **Distribution** | Gemini app, Gemini API, Google AI Studio, Gemini for business, Google Antigravity | [p. 4, Distribution](./gemini-4-neon.pdf#page=4) |

---

## 2. Key Technical Highlights

- **Unified 1M Long Decode**: Supports a 1M-token combined input-output window with 64K default synchronous output and up to 1M tokens via background long decode ([p. 2, Outputs](./gemini-4-neon.pdf#page=2)).
- **Enterprise & Agentic Focus**: Explicitly built for long-running agent workflows, complex tool-heavy tasks, cyber defensive tasks (secure code generation, pentesting, vulnerability finding/patching), and iterative repository debugging ([p. 5–6, Intended Usage](./gemini-4-neon.pdf#page=6)).
- **Refusal & Safety Calibration**: Compared to Gemini 4 Hydrogen, Neon improves Image-to-Text safety (+1.90pp), refusal tone (+1.25pp), and reduces unjustified over-refusals by 3.00pp ([p. 7–8, Training & Dev Eval](./gemini-4-neon.pdf#page=8)).

---

## 3. Benchmarks

| Benchmark | Category | Gemini 4 Neon | Claude Opus 5.5 | GPT-6.2 Sol | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- |
| AA Index v5.0.1 | Capability Index | **61** | 59 | 57 | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| Vals Index v2.2 | Capability Index | **70.9%** | 70.1% | 66.1% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| CursorBench 4.1 | Agentic Coding | **65.4%** | 58.1% | — | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| Terminal-bench 4.1 | Agentic Coding | 65.2% | **65.8%** | 61.5% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| FrontierCode 2.0 | Agentic Coding | 46.2% | **47.3%** | 43.8% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| SWE-sweep (Provider harness) | Agentic Coding | **39.0%** | 10.1% | 8.3% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| AutomationBench | Knowledge Work | **56.3%** | 42.5% | 41.3% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| Agents' Last Exam v1.1 | Knowledge Work | **75.8%** | 71.6% | 73.0% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| RiemannBench | Science & Math | **84.0%** | 80.0% | 80.0% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| HLE-Diamond | Reasoning | **71.3%** | 67.9% | 64.0% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| LVBench | Multimodal | **89.0%** | 83.7% | 87.6% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| GraphWalks (256k–1M, F1) | Long Context | **95.2%** | 66.8% | 80.1% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |
| SEC-bench Pro | Cybersecurity | **90.5%** | — | 88.3% | [p. 5, Results](./gemini-4-neon.pdf#page=5) |

---

## 4. Safety, Alignment & Limitations

- **Frontier Safety Framework (FSF)**: Under Material Capability Change (MCC) assessment relative to Gemini 4 Argon, Neon fell below the MCC threshold so Argon's T/CCL determinations carry forward: Biological Uplift CCL, Cybersecurity Uplift CCL, and Loss of Control Stealth/Situational Awareness TCL cannot be ruled out (mitigations deployed); Chemical/Radiological/Nuclear Uplift TCL, Harmful Manipulation CCL, and ML R&D Acceleration/Automation CCLs are not reached ([p. 8–10, Frontier Safety Assessment](./gemini-4-neon.pdf#page=9)).

---

## 5. Personal Reading Notes & Takeaways

- Standout numbers on long-context (`GraphWalks` 95.2% at 256k–1M) and cybersecurity (`SEC-bench Pro` 90.5%), plus background 1M-token long decode support.
