from __future__ import annotations
import argparse
from collections import Counter
from pathlib import Path
from .dataset import load_jsonl


def main() -> None:
    parser = argparse.ArgumentParser(prog="evalforge", description="EvalForge benchmark utilities")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="validate a benchmark JSONL file")
    validate.add_argument("dataset", type=Path)
    args = parser.parse_args()
    if args.command == "validate":
        rows = load_jsonl(args.dataset)
        counts = Counter(row["category"] for row in rows)
        print(f"Valid: {len(rows)} cases")
        for category, count in sorted(counts.items()):
            print(f"  {category}: {count}")

if __name__ == "__main__":
    main()
