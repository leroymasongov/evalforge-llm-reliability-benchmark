"""Loading and validating the versioned EvalForge JSONL dataset."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

REQUIRED = {"id", "version", "category", "prompt", "expected", "scoring", "tags"}
CATEGORIES = {"factual_qa", "instruction_following", "structured_output", "reasoning", "robustness"}


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    with Path(path).open(encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Line {line_no}: invalid JSON: {exc}") from exc
            missing = REQUIRED - item.keys()
            if missing:
                raise ValueError(f"Line {line_no}: missing fields: {', '.join(sorted(missing))}")
            if item["id"] in seen:
                raise ValueError(f"Line {line_no}: duplicate id {item['id']!r}")
            if item["category"] not in CATEGORIES:
                raise ValueError(f"Line {line_no}: unsupported category {item['category']!r}")
            if not isinstance(item["prompt"], str) or not item["prompt"].strip():
                raise ValueError(f"Line {line_no}: prompt must be a non-empty string")
            if not isinstance(item["tags"], list):
                raise ValueError(f"Line {line_no}: tags must be an array")
            seen.add(item["id"])
            rows.append(item)
    return rows
