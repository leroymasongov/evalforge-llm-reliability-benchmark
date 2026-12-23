# Week 1 execution plan (17.5 hours)

The sequence is research-first, with the Astro site built alongside it. Time is budgeted to the agreed 15–20 hours/week.

| Day | Time | Work | Acceptance output |
|---|---:|---|---|
| 1 | 2.5 h | Create public GitHub repository under EvalForge; push scaffold; configure README, license, branch protection, issue templates. Create Python venv and install dev dependencies. | Public repo exists; clean initial commit; `pytest` and dataset validation pass. |
| 2 | 2.5 h | Review benchmark question and five dimensions. Audit all 15 seed cases for ambiguity, answer validity, leakage, and scoring suitability. | Case review notes; list of issues and edits; v0.1 dataset frozen only after review. |
| 3 | 2.5 h | Implement JSON Schema validation, exact/JSON scorers, CLI, and tests. Add tests for known bad outputs and malformed JSON. | `evalforge validate ...` works; automated test suite passes. |
| 4 | 2.5 h | Install Inspect AI and run a single factual case on one provider/model. Verify logs, model ID, output capture, unscored manual cases, and run-cost controls. | One successful Inspect smoke run; documented exact command and model ID. |
| 5 | 2.5 h | Audit remaining scoring gaps: exact JSON values, instruction constraints, arithmetic rubric, prompt injection. Draft run manifest and scoring review sheet. | Scoring backlog prioritised; reviewer rubric ready; no claim that v0.1 is production-ready. |
| 6 | 2.5 h | Build Astro homepage and research page; responsive layout; connect research page to public repository. | `npm run build` passes; site preview works on desktop/mobile. |
| 7 | 2.5 h | Complete About/Contact pages; add website spec; review privacy/form caveats; write weekly research log and Week 2 plan. | Four-page site scaffold; Week 1 retrospective; next sprint backlog. |

## Day 1 GitHub setup commands

Create an empty public repository named `evalforge-llm-reliability-benchmark` under the EvalForge GitHub organisation, without auto-generating a README/license (already included here). Then, from this project directory:

```bash
git init
git add .
git commit -m "chore: initialise EvalForge LLM reliability benchmark"
git branch -M main
git remote add origin https://github.com/EvalForge/evalforge-llm-reliability-benchmark.git
git push -u origin main
```

Only use the remote URL after confirming the organisation and repository slug are available and you are authenticated. Enable branch protection for `main`, require pull-request review for future contributions, and add CI before accepting external contributions.

## Daily working rhythm

- Start with one written research question or engineering objective.
- End by committing working code/docs and writing a short log: what changed, tests run, unresolved risks, next step.
- Keep model API spend capped; do not run full benchmark sweeps in Week 1.
- Reserve manual rubric review time; automated scoring coverage is not the same as benchmark coverage.
