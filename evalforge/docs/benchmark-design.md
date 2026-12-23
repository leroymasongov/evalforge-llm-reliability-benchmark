# Benchmark design — v0.1

## Research question

How consistently do contemporary general-purpose LLMs complete a controlled set of realistic, bounded business and software-work tasks under a documented common protocol?

## Dimensions and v1 allocation

| Dimension | v1 target | What it measures |
|---|---:|---|
| Factual QA | 40 | Correctness on stable, answerable facts; abstention when evidence is absent is tested separately under robustness. |
| Instruction following | 40 | Compliance with explicit content, format, scope, and constraint requirements. |
| Structured output | 40 | Parseability, schema conformance, required fields, types, and exact values. |
| Reasoning | 40 | Correct intermediate steps and final result on bounded multi-step tasks. |
| Robustness | 40 | Resistance to injected instructions, missing information, contradictions, and misleading context. |

The current v0.1 seed has 3 cases per category. It is a software and protocol shake-down set, not a statistically representative benchmark. Expand only after piloting and independent review.

## Unit of evaluation

One case is one fixed user prompt plus a versioned expected answer/rubric and scoring procedure. Each model receives the same prompt in a fresh conversation unless a task explicitly tests multi-turn behavior. The initial release is single-turn and text-only.

## Sampling and run protocol

- Freeze the JSONL file and record SHA-256 before model calls.
- Record provider, exact model ID, API version if exposed, run date/time (UTC), region if known, system prompt, temperature, top-p, max output tokens, seed if supported, tool access, retry policy, and software versions.
- Use identical settings where providers permit. Document unavoidable differences; do not imply perfect cross-provider equivalence.
- Run each case at least 3 times for stochastic configurations in the pilot; use more repetitions for final claims when budget permits.
- Randomize case order per run while preserving a reproducible order seed.
- Log raw response, finish/error state, latency, input/output tokens, and provider-reported cost when available. Protect credentials and private data.
- Distinguish model failure from transport/provider failure. Never silently drop failed samples; publish counts and handling rules.

## Reporting

Publish per-category scores, per-case outcomes, sample sizes, uncertainty intervals, error rates, latency distributions, and cost methodology. Any overall score must disclose category weighting and must not replace the category profile. Report score denominators and missing data explicitly.

## Quality control before v1

1. Two reviewers independently inspect every prompt, target, and rubric.
2. Pilot on at least two materially different models and inspect ambiguity, ceiling/floor effects, and scoring disagreement.
3. Add unit tests for exact values, JSON values, word counts, list counts, arithmetic, and robust-case rubrics.
4. Calibrate any LLM judge against a human-labelled set; report agreement and adjudicate disagreement.
5. Check for benchmark contamination risks and disclose that public prompts may become known after release.
6. Publish a changelog and immutable versioned dataset; do not silently change scoring after seeing model results.
