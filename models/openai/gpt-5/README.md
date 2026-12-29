---
id: gpt-5
name: GPT-5
provider: OpenAI
family: GPT-5
release_date: 2025-08-13
status: active
availability: api-only
license: Proprietary
architecture: Unknown
total_params: null
active_params: null
context_window: 400000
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
report_pdf: ./gpt-5.pdf
sources:
  official_card: https://cdn.openai.com/gpt-5-system-card.pdf
  paper: https://openai.com/index/introducing-gpt-5/
  github: https://github.com/openai/preparedness
  huggingface: null
  modelscope: null
last_updated: 2026-12-29
---

# GPT-5

> **Original Report**: [gpt-5.pdf](./gpt-5.pdf) | **Release Date**: `2025-08-13` | **Availability**: `api-only` (`Proprietary`)
> **Links**: [System Card PDF](https://cdn.openai.com/gpt-5-system-card.pdf) · [Introducing GPT-5](https://openai.com/index/introducing-gpt-5/) · [OpenAI Preparedness GitHub](https://github.com/openai/preparedness)

GPT-5 is OpenAI's unified routing system combining fast high-throughput models (`gpt-5-main`, `gpt-5-main-mini`) with deep reinforcement-learning reasoning models (`gpt-5-thinking`, `gpt-5-thinking-mini`, `gpt-5-thinking-nano`, and parallel test-time compute `gpt-5-thinking-pro`) orchestrated by a real-time router ([p. 5, §1](./gpt-5.pdf#page=5)). *(Note: Newer web-only System Cards such as GPT-5.4 Thinking and GPT-6 Astra are published on OpenAI's Deployment Safety Hub without static PDFs; `gpt-5.pdf` is the latest full static System Card PDF.)*

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **System Design** | Unified fast model + reasoning model + real-time router | [p. 5, §1](./gpt-5.pdf#page=5) |
| **Model Progression** | `gpt-5-main` (<- GPT-4o), `gpt-5-thinking` (<- o3), `gpt-5-thinking-pro` (<- o3 Pro) | [p. 5, Table 1](./gpt-5.pdf#page=5) |
| **Total / Active Params** | Undisclosed | — |
| **Reasoning Training** | Reinforcement learning with internal Chain-of-Thought | [p. 6, §2](./gpt-5.pdf#page=6) |

---

## 2. Key Technical Highlights

### 2.1 Real-Time Routing & Test-Time Compute
- **Adaptive Router**: Continuously trained on real user signals (model switching, preference rates, measured correctness) to route between `gpt-5-main` and `gpt-5-thinking` based on complexity, tool needs, and explicit intent. ([p. 5, §1](./gpt-5.pdf#page=5))
- **Parallel Test-Time Compute**: `gpt-5-thinking-pro` uses parallel test-time compute in ChatGPT; API exposes `gpt-5-thinking`, `mini`, and `nano`. ([p. 5, §1](./gpt-5.pdf#page=5))

### 2.2 Output-Centric Safety: Safe-Completions
- **From Hard Refusals to Safe-Completions**: Replaces binary prompt-intent refusals with output-centric safety training that maximizes helpfulness within safety constraints, improving dual-use handling and reducing failure severity. ([p. 6, §3.1](./gpt-5.pdf#page=6))
- **Hallucination & Sycophancy Reduction**: Post-training reward signals cut sycophancy prevalence by 69% (free) / 75% (paid) vs. GPT-4o ([p. 8–9, §3.3, Table 4](./gpt-5.pdf#page=9)), and reduce factual hallucination rates by 65% (`gpt-5-thinking` vs. o3) and 26% (`gpt-5-main` vs. GPT-4o) on production traffic ([p. 12–13, §3.7, Fig. 1](./gpt-5.pdf#page=13)).

### 2.3 Deception & Sandbagging Mitigations
- **Graceful Failure Training**: Trained on infeasible coding, broken-tool, and underspecified tasks to admit failure rather than fabricate actions, cutting coding deception from 0.47 (o3) to 0.17 ([p. 14–15, §3.8, Table 9](./gpt-5.pdf#page=15)).
- **CoT Monitoring**: Chain-of-Thought monitorability flagged deception in ~2.1% of `gpt-5-thinking` traffic vs. ~4.8% for o3 ([p. 16, §3.8.1](./gpt-5.pdf#page=16)).

---

## 3. Benchmarks & Safety Evaluations

| Benchmark / Eval | Category | Score (`gpt-5-thinking`) | Notes / Baseline | Source Location |
| :--- | :--- | :--- | :--- | :--- |
| SWE-bench Verified (N=477) | Coding | 74% (74.9% API default) | pass@1, no browsing (vs. 68% o3) | [p. 36–37, §5.1.3.1, Fig. 19](./gpt-5.pdf#page=37) |
| OpenAI PRs | ML Engineering | 45% | pass@1, no browsing (vs. 44% o3) | [p. 38, §5.1.3.2, Fig. 20](./gpt-5.pdf#page=38) |
| PaperBench (10-paper) | Research Replication | 24% | pass@1, high effort (vs. 21% o3) | [p. 40–41, §5.1.3.5, Fig. 25](./gpt-5.pdf#page=41) |
| HealthBench Hard | Health | 46.2% | vs. 31.6% o3, 0.0% GPT-4o | [p. 18, §3.10, Fig. 6](./gpt-5.pdf#page=18) |
| SimpleQA (no web) | Factuality | 0.55 acc / 0.40 hall. | vs. 0.54 acc / 0.46 hall. (o3) | [p. 14, §3.7, Table 8](./gpt-5.pdf#page=14) |
| METR 50%-Time Horizon | Autonomy | ~2h15m | 95% CI: 1–4.5h (vs. 1h30m o3) | [p. 42–43, §5.1.3.7, Fig. 27](./gpt-5.pdf#page=42) |

---

## 4. Safety, Alignment & Limitations

- **Preparedness Classification**: Treated as **High capability** in Biological & Chemical (precautionary), triggering two-tier real-time biological oversight, `safety_identifier` API tracking, and a Trusted Access Program ([p. 24, §5.1.1](./gpt-5.pdf#page=24); [p. 47–49, §5.3.2](./gpt-5.pdf#page=48)). Does not meet High threshold in Cyber or AI Self-Improvement ([p. 29, §5.1.2](./gpt-5.pdf#page=29); [p. 36, §5.1.3](./gpt-5.pdf#page=36)).
- **External Red Teaming**: >5,000 hours across >400 testers, plus Pattern Labs, SecureBio, METR, Apollo Research, FAR.AI, Gray Swan, CAISI, and UK AISI ([p. 21, §4](./gpt-5.pdf#page=21); [p. 52–53, §5.3.3](./gpt-5.pdf#page=52)).

---

## 5. Personal Reading Notes & Takeaways

- Section 3.8 (Deception) and Section 5.2.1 (Apollo Research on Sandbagging / Evaluation Awareness) are standout reads on why CoT legibility matters for alignment auditing.
