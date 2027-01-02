# LLM Model Card & Technical Report Notes

A structured repository for archiving official LLM **Model Cards / Technical Reports (PDFs)** alongside **English technical highlight notes (Markdown)** with exact page, section, figure, and table citations back to the source PDFs, plus open-source repository and weight links where applicable.

## Repository Structure

Each model has its own directory under its **provider (company/organization)** folder, containing both the original PDF and the Markdown technical highlights:

```text
ModelCard/
├── README.md                    # Overview & auto-generated model index
├── CONTRIBUTING.md              # Naming, PDF citation, and note-taking conventions
├── templates/
│   └── model-card.template.md   # Standard Model Card + Report Highlights template
├── schemas/
│   └── model-card.schema.json   # Metadata schema for frontmatter validation
├── scripts/
│   ├── validate.py              # Validate frontmatter & report PDF references
│   └── build_index.py           # Auto-generate the model index table below
└── models/
    └── <provider>/              # Company/org slug (e.g., moonshot, zhipu, xiaomi, alibaba)
        └── <model-slug>/        # Model slug (e.g., kimi-k2, glm-4.5, mimo-7b, qwen3-235b-a22b)
            ├── <model-slug>.pdf # Original official report / system card PDF
            └── README.md        # Technical highlights with ./<model-slug>.pdf#page=X & open-source links
```

## Covered Providers

| Provider Directory | Company / Organization | Model Series |
| :--- | :--- | :--- |
| `openai` | OpenAI | GPT / o-series |
| `anthropic` | Anthropic | Claude series |
| `google` | Google / Google DeepMind | Gemini series |
| `xai` | xAI | Grok series |
| `meta` | Meta | Llama series |
| `deepseek` | DeepSeek | DeepSeek-V / DeepSeek-R series |
| `alibaba` | Alibaba | Qwen series |
| `tencent` | Tencent | Hunyuan series |
| `moonshot` | Moonshot AI | Kimi series |
| `minimax` | MiniMax | MiniMax series |
| `zhipu` | Zhipu AI | GLM series |
| `xiaomi` | Xiaomi | MiMo series |

## Usage

```bash
# Validate all model cards and check linked report PDFs
python3 scripts/validate.py

# Rebuild the model index table in README.md
python3 scripts/build_index.py
```

<!-- MODEL_INDEX_START -->
## Model Index

| Model | Provider | Release | Availability | Architecture & Params | Context | Report | Open Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [Grok 5](models/xai/grok-5/README.md) | xAI | 2026-12-31 | `api-only` (Proprietary) | Unknown (1.8T) | 576K | — | — |
| [Claude Opus 5.6](models/anthropic/claude-opus-5.6/README.md) | Anthropic | 2026-12-21 | `api-only` (Proprietary) | Unknown (Undisclosed) | 1M | — | — |
| [DeepSeek-V4.1-Flash](models/deepseek/deepseek-v4.1-flash/README.md) | DeepSeek | 2026-12-14 | `weights-and-api` (MIT) | MoE (552B / 16B (decode) / 8B (prefill) active) | 1M | [PDF](models/deepseek/deepseek-v4.1-flash/deepseek-v4.1-flash.pdf) | [GitHub](https://github.com/deepseek-ai) · [HF](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) |
| [GLM-5.4](models/zhipu/glm-5.4/README.md) | Zhipu AI | 2026-12-01 | `api-only` (Proprietary) | Hybrid (754B / 40B active) | 1M | — | [GitHub](https://github.com/zai-org/GLM-5) · [HF](https://huggingface.co/zai-org/GLM-5.3) |
| [MiMo-V2.6 (Pro & Flash)](models/xiaomi/mimo-v2.6/README.md) | Xiaomi | 2026-12-01 | `open-weights` (MIT) | Hybrid (1.02T (Pro) / 310B (Flash) / 42B (Pro) / 15B (Flash) active) | 1M | [PDF](models/xiaomi/mimo-v2.6/mimo-v2.6.pdf) | [GitHub](https://github.com/XiaomiMiMo) · [HF](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) |
| [GPT-6.3 Astra](models/openai/gpt-6.3-astra/README.md) | OpenAI | 2026-11-01 | `api-only` (Proprietary) | Unknown (Undisclosed) | Undisclosed | — | [GitHub](https://github.com/openai/preparedness) |
| [Gemini 4 Neon](models/google/gemini-4-neon/README.md) | Google | 2026-11-01 | `api-only` (Proprietary) | Unknown (Undisclosed) | 1M | [PDF](models/google/gemini-4-neon/gemini-4-neon.pdf) | — |
| [Hunyuan-A13B](models/tencent/hunyuan-a13b/README.md) | Tencent | 2026-09-23 | `open-weights` (Tencent Hunyuan Community License) | MoE (80B / 13B active) | 256K | [PDF](models/tencent/hunyuan-a13b/hunyuan-a13b.pdf) | [GitHub](https://github.com/Tencent-Hunyuan/Hunyuan-A13B) · [HF](https://huggingface.co/tencent) |
| [Grok 4.7](models/xai/grok-4.7/README.md) | xAI | 2026-09-21 | `api-only` (Proprietary) | Unknown (Undisclosed) | 500K | [PDF](models/xai/grok-4.7/grok-4.7-training-summary.pdf) | — |
| [Qwen3.8-Flash-Next](models/alibaba/qwen3.8-flash-next/README.md) | Alibaba | 2026-08-31 | `open-weights` (Apache-2.0) | Hybrid (125B (+51B off-accelerator n-gram) / 6B active) | 1M | [PDF](models/alibaba/qwen3.8-flash-next/qwen3.8-flash-next.pdf) | [GitHub](https://github.com/QwenLM) · [HF](https://huggingface.co/Qwen) |
| [Kimi K3](models/moonshot/kimi-k3/README.md) | Moonshot AI | 2026-07-23 | `weights-and-api` (Modified MIT) | Hybrid (2.78T / 104.2B active) | 1M | [PDF](models/moonshot/kimi-k3/kimi-k3.pdf) | [GitHub](https://github.com/MoonshotAI/Kimi-K3) · [HF](https://huggingface.co/moonshotai/Kimi-K3) |
| [GLM-5.2](models/zhipu/glm-5.2/README.md) | Zhipu AI | 2026-06-16 | `weights-and-api` (MIT) | MoE (744B / 40B active) | 1M | [PDF](models/zhipu/glm-5.2/indexcache-glm-5.2.pdf) | [GitHub](https://github.com/zai-org/GLM-5) · [HF](https://huggingface.co/zai-org/GLM-5.2) |
| [MiniMax-M3](models/minimax/minimax-m3/README.md) | MiniMax | 2026-06-12 | `open-weights` (Custom Community License) | MoE (428B / 23B active) | 1M | [PDF](models/minimax/minimax-m3/minimax-m3.pdf) | [GitHub](https://github.com/MiniMax-AI/MSA) · [HF](https://huggingface.co/MiniMaxAI/MiniMax-M3) |
| [DeepSeek-V4-Pro](models/deepseek/deepseek-v4-pro/README.md) | DeepSeek | 2026-04-26 | `weights-and-api` (MIT) | MoE (1.6T / 49B active) | 1M | [PDF](models/deepseek/deepseek-v4-pro/deepseek-v4-pro.pdf) | [GitHub](https://github.com/deepseek-ai) · [HF](https://huggingface.co/collections/deepseek-ai/deepseek-v4) |
| [GLM-5](models/zhipu/glm-5/README.md) | Zhipu AI | 2026-02-24 | `weights-and-api` (MIT) | MoE (744B / 40B active) | 202,752 | [PDF](models/zhipu/glm-5/glm-5.pdf) | [GitHub](https://github.com/zai-org/GLM-5) · [HF](https://huggingface.co/zai-org/GLM-5) |
| [MiMo-V2-Flash](models/xiaomi/mimo-v2-flash/README.md) | Xiaomi | 2026-01-08 | `open-weights` (MIT) | Hybrid (309B / 15B active) | 262,144 | [PDF](models/xiaomi/mimo-v2-flash/mimo-v2-flash.pdf) | [GitHub](https://github.com/XiaomiMiMo/MiMo-V2-Flash) · [HF](https://huggingface.co/XiaomiMiMo) |
| [GPT-5](models/openai/gpt-5/README.md) | OpenAI | 2025-08-13 | `api-only` (Proprietary) | Unknown (Undisclosed) | 400K | [PDF](models/openai/gpt-5/gpt-5.pdf) | [GitHub](https://github.com/openai/preparedness) |
| [Llama 4 Maverick (17Bx128E)](models/meta/llama-4-maverick/README.md) | Meta | 2025-04-05 | `open-weights` (Llama 4 Community License) | MoE (400B / 17B active) | 1M | — | [GitHub](https://github.com/meta-llama/llama-models) · [HF](https://huggingface.co/meta-llama) |
<!-- MODEL_INDEX_END -->
