---
id: mimo-v2-flash
name: MiMo-V2-Flash
provider: Xiaomi
family: MiMo-V2
release_date: 2026-01-08
status: active
availability: open-weights
license: MIT
architecture: Hybrid
total_params: 309B
active_params: 15B
context_window: 262144
max_output_tokens: null
modalities:
  input:
    - text
  output:
    - text
capabilities:
  - reasoning
  - coding
  - agentic-tool-use
  - long-context
report_pdf: ./mimo-v2-flash.pdf
sources:
  official_card: https://github.com/XiaomiMiMo/MiMo-V2-Flash
  paper: https://arxiv.org/abs/2601.02780
  github: https://github.com/XiaomiMiMo/MiMo-V2-Flash
  huggingface: https://huggingface.co/XiaomiMiMo
  modelscope: null
last_updated: 2026-12-29
---

# MiMo-V2-Flash

> **Original Report**: [mimo-v2-flash.pdf](./mimo-v2-flash.pdf) | **Release Date**: `2026-01-08` | **Availability**: `open-weights` (`MIT`)
> **Links**: [arXiv:2601.02780](https://arxiv.org/abs/2601.02780) · [GitHub (`XiaomiMiMo/MiMo-V2-Flash`)](https://github.com/XiaomiMiMo/MiMo-V2-Flash) · [Hugging Face (`XiaomiMiMo`)](https://huggingface.co/XiaomiMiMo)

MiMo-V2-Flash is Xiaomi's **309B total / 15B active** MoE model pre-trained on **27T tokens** (FP8 mixed-precision), combining a **5:1 Hybrid Sliding Window Attention (128-token window + learnable sink bias)** architecture, lightweight **3-layer MTP** speculative decoding (**2.6× speedup**), and **Multi-Teacher On-Policy Distillation (MOPD)** ([p. 1, Abstract](./mimo-v2-flash.pdf#page=1); [p. 4–6, §1–2.2](./mimo-v2-flash.pdf#page=5)).

---

## 1. Architecture & Specifications

| Attribute | Value | Source Location |
| :--- | :--- | :--- |
| **Architecture** | 48 layers: 39 SWA ($W=128$, 64Q/8KV) + 9 GA (64Q/4KV), 5:1 ratio | [p. 5–6, §2.1 & Table 1](./mimo-v2-flash.pdf#page=6) |
| **Total / Active Params** | 309B / 15B (256 routed experts, 8 active, 0 shared) | [p. 5–6, §2.1 & Table 1](./mimo-v2-flash.pdf#page=6) |
| **MTP Block** | 3 layers (0.33B params each; dense FFN + SWA) | [p. 5–6, §2.1 & Table 1](./mimo-v2-flash.pdf#page=6) |
| **Context Window** | 256K (262,144 tokens; 32K->256K RoPE base 640K->5M) | [p. 10, §3.1–3.2](./mimo-v2-flash.pdf#page=10) |
| **Pre-training Corpus** | 27T tokens (0–22T general, 22–26T mid-train, 26–27T 256K ext.) | [p. 10, §3.1](./mimo-v2-flash.pdf#page=10) |

---

## 2. Key Technical Highlights

- **5:1 Hybrid SWA ($W=128$) + Learnable Attention Sink**: Yields ~6× KV-cache and attention compute reduction; ablations on 32B dense show $W=128$ with learnable sink bias outperforms both $W=512$ and All-GA on long-context and reasoning ([p. 4, §1](./mimo-v2-flash.pdf#page=4); [p. 7–8, §2.2.1–2.2.2, Tables 2–4](./mimo-v2-flash.pdf#page=7)).
- **Multi-Teacher On-Policy Distillation (MOPD)**: Trains specialized RL teachers per domain (Code, Search, Math, Reasoning, Safety), then distills them into a single student on-policy via reverse KL + ORM advantages, avoiding capability trade-offs ([p. 13–14, Fig. 3 & Table 7](./mimo-v2-flash.pdf#page=14); [p. 18, §4.4](./mimo-v2-flash.pdf#page=18)).
- **RL Stability (`R3` + `num-zeros`)**: Tracks `num-zeros` (zero-gradient params) to stabilize MoE SFT, and uses Rollout Routing Replay (`R3`) with request-level prefix caching for MoE RL ([p. 15, §4.2](./mimo-v2-flash.pdf#page=15); [p. 19–20, §4.6.1](./mimo-v2-flash.pdf#page=19)).
- **Lightweight MTP Speedup**: 3-layer dense-FFN + SWA MTP achieves up to **3.6 acceptance length** and **2.56–2.67× decoding speedup** at batch 64–96 ([p. 21–22, §5.1–5.2 & Table 10](./mimo-v2-flash.pdf#page=22)).

---

## 3. Benchmarks (Table 9)

| Benchmark | Category | MiMo-V2-Flash | Kimi-K2 Thinking | DeepSeek-V3.2 Thinking | GPT-5 High | Source Location |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| MMLU-Pro / GPQA-Diamond | Reasoning | 84.9 / 84.3 | 84.6 / 84.5 | 85.0 / 82.4 | **87.5** / **85.7** | [p. 20, Table 9](./mimo-v2-flash.pdf#page=20) |
| AIME 2025 / LiveCodeBench-v6 | Math / Code | 94.1 / **85.1** | 94.5 / 83.1 | 93.1 / 83.3 | **94.6** / 84.5 | [p. 20, Table 9](./mimo-v2-flash.pdf#page=20) |
| SWE-Bench Verified / Multilingual | Code Agent | 73.4 / **71.7** | 71.3 / 61.1 | 73.1 / 70.2 | **74.9** / 55.3 | [p. 20, Table 9](./mimo-v2-flash.pdf#page=20) |
| LongBench V2 | Long Context | **60.6** | 48.1 | 58.4 | — | [p. 20, Table 9](./mimo-v2-flash.pdf#page=20) |
| $\tau^2$-Bench | General Agent | **80.3** | 74.3 | **80.3** | 80.2 | [p. 20, Table 9](./mimo-v2-flash.pdf#page=20) |

---

## 4. Personal Reading Notes & Takeaways

- Remarkable parameter efficiency: 15B active params matching 32B–37B active MoE peers, with concrete insights on $W=128$ SWA inductive bias (§2.2.2) and SWE-Bench `git log --all` reward hacking (Appendix B, p. 31).
