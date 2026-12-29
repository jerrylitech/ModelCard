#!/usr/bin/env python3
"""Rebuild the model index table in README.md from models/*/*/*.md frontmatter."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from validate import MODELS_DIR, ROOT, parse_frontmatter

README_PATH = ROOT / "README.md"
START_MARKER = "<!-- MODEL_INDEX_START -->"
END_MARKER = "<!-- MODEL_INDEX_END -->"


def _fmt_context(ctx: Any) -> str:
    if not isinstance(ctx, int):
        return "Undisclosed"
    if ctx >= 1_000_000 and ctx % 1_000_000 == 0:
        return f"{ctx // 1_000_000}M"
    if ctx >= 1000 and ctx % 1000 == 0:
        return f"{ctx // 1000}K"
    return f"{ctx:,}"


def _fmt_params(fm: dict[str, Any]) -> str:
    arch = fm.get("architecture", "Unknown")
    total = fm.get("total_params")
    active = fm.get("active_params")
    if total and active:
        return f"{arch} ({total} / {active} active)"
    if total:
        return f"{arch} ({total})"
    return f"{arch} (Undisclosed)"


def _fmt_report(md_path: Path, fm: dict[str, Any]) -> str:
    report_pdf = fm.get("report_pdf")
    if not isinstance(report_pdf, str) or not report_pdf:
        return "—"
    resolved = (md_path.parent / report_pdf).resolve()
    rel_from_root = resolved.relative_to(ROOT).as_posix() if resolved.is_relative_to(ROOT) else report_pdf
    if resolved.exists():
        return f"[PDF]({rel_from_root})"
    return f"Pending (`{rel_from_root}`)"


def _fmt_open_source(fm: dict[str, Any]) -> str:
    sources = fm.get("sources")
    if not isinstance(sources, dict):
        return "—"
    links: list[str] = []
    if isinstance(sources.get("github"), str) and sources["github"]:
        links.append(f"[GitHub]({sources['github']})")
    if isinstance(sources.get("huggingface"), str) and sources["huggingface"]:
        links.append(f"[HF]({sources['huggingface']})")
    if isinstance(sources.get("modelscope"), str) and sources["modelscope"]:
        links.append(f"[MS]({sources['modelscope']})")
    return " · ".join(links) if links else "—"


def build_table() -> str:
    cards = sorted(
        p for p in MODELS_DIR.glob("*/*/*.md")
        if p.name == "README.md" or p.stem == p.parent.name
    )
    if not cards:
        return (
            "_No model cards indexed yet. Add a card under `models/<provider>/<model-slug>/README.md` "
            "and run `python3 scripts/build_index.py`._"
        )

    rows: list[tuple[str, str, str]] = []
    for card in cards:
        fm, _ = parse_frontmatter(card)
        rel_md = card.relative_to(ROOT).as_posix()
        name = fm.get("name", card.parent.name)
        provider = fm.get("provider", card.parent.parent.name)
        release_date = str(fm.get("release_date", ""))
        availability = fm.get("availability", "unknown")
        lic = fm.get("license", "Unknown")
        arch_params = _fmt_params(fm)
        ctx = _fmt_context(fm.get("context_window"))
        report = _fmt_report(card, fm)
        open_src = _fmt_open_source(fm)

        row_md = (
            f"| [{name}]({rel_md}) | {provider} | {release_date} | "
            f"`{availability}` ({lic}) | {arch_params} | {ctx} | {report} | {open_src} |"
        )
        rows.append((release_date, str(provider).lower(), row_md))

    rows.sort(key=lambda x: (x[0], x[1]), reverse=True)

    header = [
        "## Model Index",
        "",
        "| Model | Provider | Release | Availability | Architecture & Params | Context | Report | Open Source |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    return "\n".join(header + [r[2] for r in rows])


def main() -> int:
    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        flags=re.DOTALL,
    )
    if not pattern.search(readme):
        raise SystemExit("README.md is missing MODEL_INDEX_START / MODEL_INDEX_END markers.")

    table = build_table()
    replacement = f"{START_MARKER}\n{table}\n{END_MARKER}"
    updated = pattern.sub(replacement, readme, count=1)
    README_PATH.write_text(updated, encoding="utf-8")
    print(f"Updated {README_PATH.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
