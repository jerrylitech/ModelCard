# Contributing & Note-Taking Conventions

## 1. Directory & File Naming

Each model gets its own directory under `models/<provider>/<model-slug>/`, where `<provider>` is strictly the **company / organization name** (not the model family name):

```text
models/<provider>/<model-slug>/
├── <model-slug>.pdf    # Original official Model Card / System Card / Technical Report
└── README.md           # English technical highlight notes (or <model-slug>.md)
```

- **Provider folder** (company/org slug): `openai`, `anthropic`, `google`, `xai` (Grok), `meta`, `deepseek`, `alibaba` (Qwen), `tencent` (Hunyuan), `moonshot` (Kimi), `minimax`, `zhipu` (GLM), `xiaomi` (MiMo).
- **Model folder** (kebab-case): `kimi-k2`, `glm-4.5`, `minimax-m1`, `mimo-7b`, `qwen3-235b-a22b`, `deepseek-r1`.
- **Original PDF**: `<model-slug>.pdf` inside the same model directory, so relative links are short and self-contained.

## 2. Exact PDF Location Citations & Open-Source Links

Every technical claim, architecture detail, training recipe, or benchmark number in the Markdown note **must** link back to its exact location in the co-located PDF:

- **Inline citation format**:
  `[p. <page>, §<section>](./<model-slug>.pdf#page=<page>)`
- **With Figure / Table**:
  `[p. 12, §3.2, Fig. 4](./deepseek-r1.pdf#page=12)`
  `[p. 18, §4.1, Table 3](./kimi-k2.pdf#page=18)`
- **Page numbering**: Always use the **PDF viewer 1-indexed page number** for `#page=N` so clicking the link jumps directly to the right page. If the printed page number differs, note both if helpful (e.g., `p. 12 (printed p. 10)`).
- **Open-Source Links**: Whenever a model has open weights or open-source code, include links to **GitHub**, **Hugging Face**, and/or **ModelScope** in both the YAML frontmatter (`sources`) and the top header / Links section of the Markdown note.

## 3. Undisclosed Information

If a model's report or system card does not disclose a metric (e.g., parameter count for proprietary models), write `Undisclosed` (or `null` in YAML frontmatter) — never guess or extrapolate.

## 4. Validation & Index Update

Before committing:

```bash
python3 scripts/validate.py
python3 scripts/build_index.py
```
