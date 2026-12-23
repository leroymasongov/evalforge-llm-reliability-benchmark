"""Inspect AI adapter for the EvalForge JSONL benchmark.

Manual-rubric cases are deliberately left unscored in Inspect and must be
reviewed using the documented human rubric before reporting.
"""
from __future__ import annotations
import json
from pathlib import Path
import sys

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.scorer import Score, accuracy, scorer, stderr
from inspect_ai.solver import TaskState, generate

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from evalforge.dataset import load_jsonl  # noqa: E402
from evalforge.scorers import score_case  # noqa: E402


@scorer(metrics=[accuracy(), stderr()])
def evalforge_deterministic():
    async def score(state: TaskState, target):
        case = json.loads(target.text)
        if case["scoring"]["method"] == "manual_rubric":
            return Score.unscored(
                reason="human_review_required",
                answer=state.output.completion,
                explanation="This case requires human rubric scoring; no automatic verdict was assigned.",
            )
        value, explanation = score_case(state.output.completion, case)
        return Score(
            value=value,
            answer=state.output.completion,
            explanation=explanation,
            metadata={"case_id": case["id"], "category": case["category"]},
        )
    return score


@task
def evalforge_reliability(dataset_path: str = str(ROOT / "datasets" / "benchmark_v0.1.jsonl")):
    cases = load_jsonl(dataset_path)
    samples = [
        Sample(input=case["prompt"], target=json.dumps(case, ensure_ascii=False))
        for case in cases
    ]
    return Task(dataset=samples, solver=generate(), scorer=evalforge_deterministic())
