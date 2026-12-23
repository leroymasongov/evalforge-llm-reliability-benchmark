from pathlib import Path
from evalforge.dataset import load_jsonl

ROOT = Path(__file__).resolve().parents[1]


def test_seed_dataset_loads_and_has_three_cases_per_category():
    rows = load_jsonl(ROOT / "datasets" / "benchmark_v0.1.jsonl")
    assert len(rows) == 15
    counts = {category: sum(row["category"] == category for row in rows)
              for category in {row["category"] for row in rows}}
    assert set(counts.values()) == {3}
