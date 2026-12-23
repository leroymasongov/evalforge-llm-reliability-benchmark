# EvalForge LLM Reliability Benchmark

**Prove your AI works.** An independent, research-led benchmark for measuring practical LLM reliability.

> Status: research prototype / v0.1.0-dev. This is not a certification, leaderboard, or claim of comprehensive model capability.

## What this is

The first EvalForge research release is a controlled benchmark of realistic, bounded tasks across five dimensions: factual QA, instruction following, structured output, multi-step reasoning, and robustness. The initial seed set contains 15 authored cases (3 per dimension). The v1 research target is 200 cases (40 per dimension), followed by a documented pilot and public results.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -e '.[dev]'
evalforge validate datasets/benchmark_v0.1.jsonl
pytest
```

Run the Inspect AI task after installing the optional evaluation dependency:

```bash
pip install -e '.[inspect,openai]'
export OPENAI_API_KEY=...       # PowerShell: $env:OPENAI_API_KEY="..."
inspect eval evals/inspect_task.py --model openai/<provider-model-id> --limit 5
```

Use an exact model identifier supported by your installed Inspect provider. Do not assume model aliases remain stable. Record the exact identifier and provider in every run manifest. Inspect's official getting-started guide: https://inspect.aisi.org.uk/.

## Repository map

- `datasets/`: versioned JSONL benchmark cases and JSON Schema.
- `src/evalforge/`: dataset validation, deterministic scoring primitives, and CLI.
- `evals/`: Inspect AI task integration.
- `docs/`: research protocol, scoring rules, benchmark design, limitations.
- `tests/`: unit tests for validation and scoring.
- `website/`: Astro marketing/research site scaffold.
- `results/` and `reports/`: generated run outputs and reports (do not commit secrets or raw sensitive customer data).

## Research integrity

1. Freeze and hash the dataset before a comparison run.
2. Use the same prompts, cases, generation settings, and tool permissions for all compared models wherever technically possible.
3. Publish model identifiers, provider, dates, settings, sample sizes, exclusions, failures, and cost/latency methodology.
4. Prefer deterministic scoring. Human-review ambiguous cases. Do not use the evaluated model as its own sole judge.
5. Report uncertainty and per-category results; do not reduce reliability to one opaque score.
6. Publish limitations and corrections alongside results.

See [`docs/methodology.md`](docs/methodology.md) before running a public comparison.

## License and contributions

The benchmark code is licensed under Apache-2.0. Dataset terms and attribution are documented separately in `datasets/README.md`. Contributions should include a rationale, expected answer, scoring rule, and adversarial review. Benchmark items are not accepted solely because they make a particular model fail.
