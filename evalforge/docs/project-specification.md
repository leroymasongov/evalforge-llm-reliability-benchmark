# EvalForge LLM Reliability Benchmark — project specification v0.1

## Objective

Build a public, reproducible benchmark and a commercial-quality evaluation workflow that demonstrates EvalForge's ability to design tests, run controlled model comparisons, score outputs, and explain reliability failures.

## MVP scope (first 7 days)

- Public Git repository under the EvalForge organisation (repository creation/push is a separate authenticated GitHub action).
- 15 authored seed cases across five dimensions.
- JSONL dataset and JSON Schema.
- Python validation and deterministic scoring primitives.
- Inspect AI adapter that runs model generations and leaves human-rubric cases explicitly unscored for later review.
- Unit tests, methodology, scoring, benchmark design, limitations, and reproducibility docs.
- Astro website scaffold with Home, Research, About, Contact pages; research and marketing site developed in parallel.

## v1 research target

200 cases (40 per dimension), after review and pilot. Add 3–4 models selected by stable API access, model availability, budget, and reproducibility. Run each test with documented settings and repeated trials where sampling is stochastic. Do not publish a leaderboard until the dataset, scoring, and protocol pass review.

## Metrics

Primary: case success rate and category score, with denominators and uncertainty. Secondary: format validity, failure/abstention rate, latency (median and p95), input/output tokens, and provider-reported or transparently estimated cost. Report per-case outcomes and failure taxonomy. Never collapse all outcomes into one headline number without the full category profile.

## Engineering decisions

- Python 3.11+; package managed with `pyproject.toml`.
- Inspect AI is the execution harness; EvalForge owns dataset definitions, deterministic scoring, analysis, and reporting.
- JSONL is the canonical dataset format; immutable versioned files are used for releases.
- JSON Schema validates the record envelope. Scoring-specific validation is explicit and tested.
- API keys are environment variables, never committed. Use a separate project/provider key with spend limits.
- Public repository contains no customer data, secrets, private prompts, or raw outputs that cannot legally be disclosed.

## Definition of done for the first research pilot

1. Dataset passes schema and unit tests.
2. A frozen hash and run manifest are created before model calls.
3. At least two distinct model configurations are evaluated on the same test subset.
4. Every failure is classified as model output, scoring ambiguity, or infrastructure/provider error.
5. Manual-rubric cases are double-scored on a sample and disagreements adjudicated.
6. Results include category profiles, limitations, run settings, sample counts, and reproducibility instructions.
7. A short research note is published with links to code and dataset version.
