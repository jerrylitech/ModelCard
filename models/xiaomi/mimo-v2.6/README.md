---
id: mimo-v2.6
name: MiMo-V2.6 (Pro & Flash)
provider: Xiaomi
family: MiMo-V2.6
release_date: 2026-12-01
status: active
availability: open-weights
license: MIT
architecture: Hybrid
total_params: 1.02T (Pro) / 310B (Flash)
active_params: 42B (Pro) / 15B (Flash)
context_window: 1000000
max_output_tokens: null
modalities:
  input:
    - text
    - image
    - video
    - audio
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
  - multimodal-understanding
  - long-context
  - cybersecurity
report_pdf: ./mimo-v2.6.pdf
sources:
  official_card: https://huggingface.co/collections/XiaomiMiMo/mimo-v26
  paper: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL/resolve/main/MiMo_V2_6_technical_report.pdf
  github: https://github.com/XiaomiMiMo
  huggingface: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
  modelscope: null
last_updated: 2027-01-02
---

# MiMo-V2.6 (Pro & Flash)

> **Original Report**: [mimo-v2.6.pdf](./mimo-v2.6.pdf) | **Release Date**: `2026-12` | **Availability**: `open-weights`
> **Links**: [HF Collection (`mimo-v26`)](https://huggingface.co/collections/XiaomiMiMo/mimo-v26) · [MiMo-V2.6-Pro-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [MiMo-V2.6-Flash-RL](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL) · [GitHub (`XiaomiMiMo`)](https://github.com/XiaomiMiMo)

MiMo-V2.6 is Xiaomi's omni-modal model family (**MiMo-V2.6-Pro**: 1.02T total / 42B active; **MiMo-V2.6-Flash**: 310B total / 15B active) with a **1M-token context window**, scaling asynchronous reinforcement learning ("You Only RL Once") across coding, general agents, visual coding, and cybersecurity toward recursive self-improvement ([p. 1, Abstract](./mimo-v2.6.pdf#page=1); [p. 3, §1](./mimo-v2.6.pdf#page=3); [p. 6, Table 1](./mimo-v2.6.pdf#page=6)).

---

## 1. Architecture & Specifications

| Attribute | MiMo-V2.6-Flash | MiMo-V2.6-Pro | Source Location |
| :--- | :--- | :--- | :--- |
| **Total / Active Params** | 310B / 15B | 1.02T / 42B | [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Main Block Layers (Total/SWA/GA)** | 48 (39 SWA / 9 GA) | 70 (60 SWA / 10 GA) | [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Experts (Total/Activated)** | 256 / 8 (no shared) | 384 / 8 (no shared) | [p. 4, §2.1](./mimo-v2.6.pdf#page=4); [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Hidden Size / SWA Window** | 4096 / 128 | 6144 / 128 | [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Vision Encoder (`MiMo-ViT`)** | 681M params (28L: 24 SWA + 4 GA, $2\times 16\times 16$ patch) | 681M params | [p. 4, §2.2](./mimo-v2.6.pdf#page=4); [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Audio Encoders** | Tokenizer 308M (24L) + Patch 127M (6L) | Same | [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |
| **Speculative Decoder** | 5 SWA draft layers (predicts 7 tokens/pass, $W=1024$) | Same | [p. 6, Table 1](./mimo-v2.6.pdf#page=6) |

---

## 2. Key Technical Highlights

- **Omni-Modal Hybrid-SWA + 7-Token Speculative Draft**: Extends MiMo-V2's $W=128$ hybrid SWA/GA backbone with `MiMo-ViT` (sink-augmented alternating row/column-major SWA + GA, trained on >4T multimodal tokens) and audio encoders, plus a 5-layer SWA speculative decoder predicting 7 subsequent tokens in one pass ([p. 4–6, §2.1–2.4 & Table 1](./mimo-v2.6.pdf#page=4)).
- **3-Axis RL Scaling ("You Only RL Once")**:
  1. *Batch & Throughput*: Fully asynchronous RL consuming **1,568 samples and 2.7–3.7B tokens per step** at up to **1M context** ([p. 1, Abstract](./mimo-v2.6.pdf#page=1)).
  2. *Environments & Harnesses*: Jointly trains across code, general agents, visual design, and cybersecurity under a **Harness Pool** + **Payload Porter** + **Sample Mixer**, with **frozen MoE router** for stability and multi-layer reward-hacking defenses ([p. 1, Abstract](./mimo-v2.6.pdf#page=1); [p. 23, §5.4](./mimo-v2.6.pdf#page=23); [p. 27–32, §6.2–6.4](./mimo-v2.6.pdf#page=27)).
  3. *Groupwise Agentic Grading*: **Groupwise Reward Synthesis (GRS)** and **Groupwise Advantage Redistribution (GAR)** compare solutions within each rollout group to reward shorter, higher-quality trajectories beyond binary pass/fail ([p. 3, §1](./mimo-v2.6.pdf#page=3); [p. 16, §4.3](./mimo-v2.6.pdf#page=16)).
- **Open-Source RL Suite**: Releases `MiMo-V2.6-Distill-Qwen-9B`, curated RL environments/verifiers, end-to-end RL framework, and composable mini-harness ([p. 4, §1](./mimo-v2.6.pdf#page=4); [p. 33–35, §7](./mimo-v2.6.pdf#page=33)).

---

## 3. Benchmarks (Table 3)

| Benchmark | Category | MiMo-V2.6-Pro | MiMo-V2.6-Flash | Claude Opus 5 | GPT-5.6 Sol | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| DeepSWE v1.1 | Code Agent | 71.9 | 67.9 | **74.0** | 73.0 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| MiMo Code Bench | Code Agent | 63.2 | 61.2 | **68.6** | 59.3 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| AutomationBench v1.0.6 | General Agent | **53.1** | 52.3 | 50.3 | 45.8 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| Toolathlon-Verified | General Agent | 76.9 | 73.6 | **80.6** | 74.9 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| GDPval-AA 2.1 | General Agent | 1673 | — | **1708** | 1588 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| Terminal Bench 2.1 | General Agent | **89.9** | 87.6 | 89.1 | 88.8 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| CyberGym / MiMo Cyber Bench | Cybersecurity | **94.0** / **95.1** | 80.2 / 77.2 | — / 66.3 | — / 47.5 | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
| MiMo Visual Coding | Visual Agent | 72.3 | 71.5 | 70.0 | **73.4** | [p. 26, Table 3](./mimo-v2.6.pdf#page=26) |
