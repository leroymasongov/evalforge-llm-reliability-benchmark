# Scoring protocol — v0.1

Scores are case-level values in [0, 1]. Report category means and the number of scored cases. Do not treat a manually scored case as zero simply because it lacks an automated scorer.

- `exact_match`: case-insensitive comparison after trimming and whitespace collapse. Punctuation and extra content remain significant.
- `contains_all`: proportion of required phrases found after whitespace normalization and case-folding. This is a development proxy, not a complete semantic judgement.
- `json_schema`: parses JSON and checks required keys and primitive types. v0.1 does **not** yet enforce exact values, nested schemas, enum constraints, or reject additional keys. Do not publish this as full JSON Schema validation.
- `manual_rubric`: requires human review. Store reviewer ID (pseudonymous), rubric decision, notes, and adjudication separately from public prompts.

Before v1, add machine-checkable exact-value assertions for structured output, richer JSON Schema validation, and explicit rubric forms for multi-constraint instruction following and reasoning. Double-score a sample and report inter-rater agreement. If an LLM judge is introduced, it must be a separate, named judge model, blinded to the evaluated model identity where feasible, calibrated against human labels, and reported separately from deterministic metrics.
