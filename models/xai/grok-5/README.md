---
id: grok-5
name: Grok 5
provider: xAI
family: Grok 5
release_date: 2026-12-31
status: preview
availability: api-only
license: Proprietary
architecture: Unknown
total_params: "1.8T"
active_params: null
context_window: 576000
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
report_pdf: null
sources:
  official_card: https://spacexsi.com/news/grok-5
  paper: null
  github: null
  huggingface: null
  modelscope: null
last_updated: 2027-01-02
---

# Grok 5 (Beta)

> **Original Report**: Official model card announced as upcoming; no PDF published yet, so `report_pdf` is `null` and exact `#page=` citations are pending | **Release Date**: `2026-12-31` (beta launch) | **Availability**: `api-only` (`Proprietary`, beta by application / selected enterprise teams)
> **Links**: [Official Announcement](https://spacexsi.com/news/grok-5)

Grok 5 is SpaceX Super Intelligence's (formerly xAI) new frontier model for coding, engineering, and knowledge work, launched in beta on 2026-12-31. It is not yet generally available: individuals apply to join the beta, enterprise customers go through their account team, and API access (`grok-5-beta`) is limited to selected enterprise teams during the beta. Grok 4.7 remains the broadly available public flagship until general availability.

---

## 1. Architecture & Specifications

| Attribute | Value | Source |
| :--- | :--- | :--- |
| **Architecture** | Looped transformer (exact MoE/active-parameter details Undisclosed in the announcement) | Official announcement |
| **Total / Active Params** | 1.8T / Undisclosed | Official announcement |
| **Training Data** | 100 trillion tokens | Official announcement |
| **Context Window** | 576,000 tokens in beta API docs; 1M long context planned after beta at 3x standard price | API docs / Official announcement |
| **Max Output** | 128,000 tokens (default, per API docs) | API docs |
| **API Pricing** | $2/M input, $6/M output, $0.2/M cached; 50% off during beta with higher usage limits | Official announcement |
| **Knowledge Cutoff** | Undisclosed | — |

---

## 2. Key Technical Highlights

### 2.1 Architecture Innovations
- **Looped Transformer**: Grok 5 runs work through the same layers more than once before answering, increasing effective depth; the announcement notes RL recipe changes were needed because the naive non-looped recipe gave high gradient variance at the higher effective depth.

### 2.2 Pre-training & Data
- **Scale & Speed**: First model on a new in-house C++ training stack, trained on 220,000 NVIDIA GB300 NVL72 GPUs in 11 days, with architecture and batch scheduling co-designed for the 72-GPU racks; median rack ran at 86% of its 136 kW rating.
- **Data Pipeline**: Rewritten data tooling finishes some pipelines in about 8 hours and most SFT experiments in under 30 minutes.

### 2.3 Post-training, RL & Reasoning
- **Rewritten RL Stack**: A central rollout framework scales looped RL across hundreds of diverse datasets and tens of millions of rollouts, spanning coding, agentic computer use, science, knowledge work, and SpaceX/Tesla engineering environments.

### 2.4 Inference & Systems Engineering
- **In-house Inference Engine**: Pure CUDA / inline PTX kernels with no external kernel or communication libraries, disaggregated prefill/decode pools over RDMA, and hierarchical prefix caching; the fleet serves 5x more tokens per GPU than with Grok 4.7.
- **Cost Efficiency**: On CodeBench 4.1 the announcement reports $4.27 average cost per task versus $15.62 for Claude Opus 5.6; on Artificial Analysis Briefcase, $7.93 versus $17.58 for GPT-6.3 Astra.

---

## 3. Benchmarks

Vendor-reported figures from the official announcement unless noted; evaluation conditions as published there.

| Benchmark | Category | Score | Notes |
| :--- | :--- | :--- | :--- |
| Artificial Analysis Intelligence Index v5.1.1 | General | 60 | vs Claude Opus 5.6 at 65, GPT-6.3 Astra at 61, Grok 4.7 at 34 |
| CodeBench 4.1 | Coding / Agent | 67.5% | $4.27 avg cost per task |
| Terminal-Bench 4.1 | Coding / Agent | 67.7% | Vendor-reported |
| SpaceX GNC Eval | Engineering | 94.8% | Highest of frontier models tested; saturates the suite |
| TeslaBench | Engineering | New record | Embedded vehicle / Optimus software tasks; exact score in announcement table |

---

## 4. Safety, Alignment & Limitations

- **Safety Testing**: Pre-beta safety testing included independent external evaluators for some high-risk domains (biological risk, cybersecurity, child safety, self-harm); dedicated safeguards limit offensive cybersecurity misuse.
- **Model Card Pending**: More safety-evaluation detail will be shared in the upcoming Grok 5 model card. Until it is published, treat benchmark and safety claims as vendor-reported.
- **Beta Status**: No general-availability date announced; access, pricing, and behavior may change during the beta.

---

## 5. Personal Reading Notes & Takeaways

- Archive the official model card PDF as `./grok-5.pdf` and add exact `[p. X, §Y](./grok-5.pdf#page=X)` citations once SpaceX Super Intelligence publishes it; then flip `status` from `preview` to `active` at general availability.
