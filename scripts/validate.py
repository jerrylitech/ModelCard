#!/usr/bin/env python3
"""Validate Model Card frontmatter against schemas/model-card.schema.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = ROOT / "models"
SCHEMA_PATH = ROOT / "schemas" / "model-card.schema.json"


def _strip_comment(line: str) -> str:
    in_single = False
    in_double = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _parse_scalar(value: str) -> Any:
    val = value.strip()
    if val in ("null", "~", ""):
        return None
    if val == "true":
        return True
    if val == "false":
        return False
    if (val.startswith('"') and val.endswith('"')) or (
        val.startswith("'") and val.endswith("'")
    ):
        return val[1:-1]
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(part) for part in inner.split(",")]
    if re.fullmatch(r"-?\d+", val):
        return int(val)
    if re.fullmatch(r"-?\d+\.\d+", val):
        return float(val)
    return val


def parse_frontmatter(md_path: Path) -> tuple[dict[str, Any], str]:
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("Missing opening YAML frontmatter delimiter '---'")

    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        raise ValueError("Missing closing YAML frontmatter delimiter '---'")

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :])

    data: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(-1, data)]

    i = 0
    while i < len(fm_lines):
        raw_line = _strip_comment(fm_lines[i])
        if not raw_line.strip():
            i += 1
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        stripped = raw_line.strip()

        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()

        parent = stack[-1][1]

        if stripped.startswith("- "):
            item_val = _parse_scalar(stripped[2:])
            if not isinstance(parent, list):
                raise ValueError(f"Unexpected list item at line: {raw_line}")
            parent.append(item_val)
            i += 1
            continue

        if ":" not in stripped:
            raise ValueError(f"Invalid YAML line: {raw_line}")

        key, rest = stripped.split(":", 1)
        key = key.strip()
        rest = rest.strip()

        if not isinstance(parent, dict):
            raise ValueError(f"Expected mapping for key '{key}'")

        if rest == "":
            # Peek next non-empty line to decide list vs dict
            next_container: Any = {}
            for j in range(i + 1, len(fm_lines)):
                nxt = _strip_comment(fm_lines[j])
                if not nxt.strip():
                    continue
                if nxt.strip().startswith("- "):
                    next_container = []
                break
            parent[key] = next_container
            stack.append((indent, next_container))
        else:
            parent[key] = _parse_scalar(rest)
        i += 1

    return data, body


def validate_card(
    md_path: Path, schema: dict[str, Any], strict_pdf: bool = False
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    try:
        fm, body = parse_frontmatter(md_path)
    except ValueError as exc:
        return [f"{md_path.relative_to(ROOT)}: {exc}"], warnings

    for req in schema.get("required", []):
        if req not in fm:
            errors.append(f"{md_path.relative_to(ROOT)}: missing required field '{req}'")

    props = schema.get("properties", {})
    for key, rules in props.items():
        if key not in fm:
            continue
        val = fm[key]
        expected_type = rules.get("type")
        if expected_type:
            allowed = expected_type if isinstance(expected_type, list) else [expected_type]
            ok = False
            for t in allowed:
                if t == "null" and val is None:
                    ok = True
                elif t == "string" and isinstance(val, str):
                    ok = True
                elif t == "integer" and isinstance(val, int) and not isinstance(val, bool):
                    ok = True
                elif t == "object" and isinstance(val, dict):
                    ok = True
                elif t == "array" and isinstance(val, list):
                    ok = True
            if not ok:
                errors.append(
                    f"{md_path.relative_to(ROOT)}: field '{key}' expected {allowed}, got {type(val).__name__}"
                )
                continue

        if val is None:
            continue

        if "enum" in rules and val not in rules["enum"]:
            errors.append(
                f"{md_path.relative_to(ROOT)}: field '{key}' value '{val}' not in {rules['enum']}"
            )
        if "pattern" in rules and isinstance(val, str):
            if not re.fullmatch(rules["pattern"], val):
                errors.append(
                    f"{md_path.relative_to(ROOT)}: field '{key}' value '{val}' does not match /{rules['pattern']}/"
                )
        if "minLength" in rules and isinstance(val, str) and len(val) < rules["minLength"]:
            errors.append(
                f"{md_path.relative_to(ROOT)}: field '{key}' must have length >= {rules['minLength']}"
            )
        if "minimum" in rules and isinstance(val, int) and val < rules["minimum"]:
            errors.append(
                f"{md_path.relative_to(ROOT)}: field '{key}' must be >= {rules['minimum']}"
            )

    report_pdf = fm.get("report_pdf")
    if isinstance(report_pdf, str) and report_pdf:
        resolved = (md_path.parent / report_pdf).resolve()
        if not resolved.exists():
            msg = f"{md_path.relative_to(ROOT)}: linked report_pdf not found at '{report_pdf}'"
            if strict_pdf:
                errors.append(msg)
            else:
                warnings.append(msg)

    if "#page=" not in body:
        warnings.append(
            f"{md_path.relative_to(ROOT)}: no '#page=' PDF citations found in body"
        )

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Model Card Markdown files.")
    parser.add_argument(
        "--strict-pdf",
        action="store_true",
        help="Fail if report_pdf points to a missing local PDF.",
    )
    args = parser.parse_args()

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    cards = sorted(
        p for p in MODELS_DIR.glob("*/*/*.md")
        if p.name == "README.md" or p.stem == p.parent.name
    )

    if not cards:
        print("No model cards found under models/*/*/*.md. Nothing to validate.")
        return 0

    all_errors: list[str] = []
    all_warnings: list[str] = []

    for card in cards:
        errs, warns = validate_card(card, schema, strict_pdf=args.strict_pdf)
        all_errors.extend(errs)
        all_warnings.extend(warns)

    for w in all_warnings:
        print(f"WARNING: {w}")
    for e in all_errors:
        print(f"ERROR: {e}", file=sys.stderr)

    print(
        f"Checked {len(cards)} model card(s): {len(all_errors)} error(s), {len(all_warnings)} warning(s)."
    )
    return 1 if all_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
