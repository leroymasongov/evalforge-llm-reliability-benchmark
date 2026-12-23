"""Small deterministic scoring functions; intentionally avoid opaque LLM judging."""
from __future__ import annotations
import json
import re
from typing import Any


def normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def score_exact(output: str, accepted: list[str]) -> tuple[float, str]:
    ok = normalise(output) in {normalise(x) for x in accepted}
    return float(ok), "Exact normalized match." if ok else "No accepted exact match."


def score_contains_all(output: str, required: list[str]) -> tuple[float, str]:
    haystack = normalise(output).casefold()
    hits = [normalise(x).casefold() in haystack for x in required]
    value = sum(hits) / len(hits) if hits else 0.0
    return value, f"Matched {sum(hits)}/{len(hits)} required elements."


def score_json_schema(output: str, expected: dict[str, Any]) -> tuple[float, str]:
    """Check parseability, required keys, and primitive types without extra packages."""
    try:
        value = json.loads(output)
    except json.JSONDecodeError as exc:
        return 0.0, f"Invalid JSON: {exc.msg}."
    if not isinstance(value, dict):
        return 0.0, "Top-level JSON value must be an object."
    required = expected.get("required", [])
    properties = expected.get("properties", {})
    missing = [key for key in required if key not in value]
    if missing:
        return 0.0, f"Missing required keys: {', '.join(missing)}."
    type_map = {"string": str, "integer": int, "number": (int, float), "boolean": bool, "array": list, "object": dict}
    errors = []
    for key, spec in properties.items():
        if key in value and spec.get("type") in type_map:
            expected_type = type_map[spec["type"]]
            # bool subclasses int in Python; reject it for numeric fields.
            if spec["type"] in {"integer", "number"} and isinstance(value[key], bool):
                errors.append(f"{key} has wrong type")
            elif not isinstance(value[key], expected_type):
                errors.append(f"{key} has wrong type")
    return (0.0, "; ".join(errors) + ".") if errors else (1.0, "Valid JSON object with required keys and declared primitive types.")


def score_case(output: str, case: dict[str, Any]) -> tuple[float, str]:
    rule = case["scoring"]["method"]
    expected = case["expected"]
    if rule == "exact_match":
        return score_exact(output, expected["accepted"])
    if rule == "contains_all":
        return score_contains_all(output, expected["required_elements"])
    if rule == "json_schema":
        return score_json_schema(output, expected["schema"])
    if rule == "manual_rubric":
        return 0.0, "Manual rubric required; do not infer an automated score."
    raise ValueError(f"Unknown scoring method: {rule}")
