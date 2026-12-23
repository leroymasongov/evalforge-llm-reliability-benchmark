# Limitations — v0.1

- Only 15 hand-authored cases are included; this is far too small for broad model rankings.
- The cases are English-language, text-only, single-turn, and mostly low-complexity.
- The seed set does not measure tool use, long-horizon agents, multimodal tasks, domain-specific expertise, privacy, cybersecurity, or production monitoring.
- Simple lexical scoring can reward keyword inclusion without semantic correctness. Manual rubrics are needed for several cases.
- The JSON checker currently checks only basic structure and primitive types, not all requested values or full JSON Schema semantics.
- Results will depend on model version, provider implementation, sampling settings, system prompts, and date.
- Public benchmark items may be memorized or appear in training data after publication.
- A benchmark score is evidence about performance on this test set under this protocol; it is not a guarantee of real-world reliability, safety, or suitability.
