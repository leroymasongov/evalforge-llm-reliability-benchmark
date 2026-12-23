# Methodology and reproducibility protocol

This document is normative for public comparison runs. Update it by version and cite the version used in every report.

## Pre-registration

Before querying models, commit the dataset hash, model list, exact model identifiers, run settings, scoring code version, sample/repetition count, exclusions, and analysis plan. Record deviations in the final report.

## Execution

Run every model against the same frozen cases. Start each case in a fresh context. Keep tool access disabled in this first text-only release. Use provider-specific adapters only where necessary and document them. Capture request/response metadata while redacting secrets and personal data.

## Scoring

Apply deterministic scoring first. Use human rubric scoring for cases marked `manual_rubric`. Reviewers should be blind to model identity where practical. Resolve disagreements through a documented adjudication step. Any future model-based grading must be calibrated and reported as a distinct method.

## Analysis

Report raw numerator/denominator, category means, case-level results, repeated-run variation, confidence intervals appropriate to the design, latency percentiles, token usage, and cost assumptions. Avoid unsupported significance claims on small samples. Do not publish a single league table without the full per-category profile and limitations.

## Release

Publish dataset version and hash, code commit, environment lockfile, model identifiers, run timestamp, protocol version, raw outputs where licensing and privacy permit, derived results, and a limitations statement. If raw outputs cannot be shared, explain why and publish enough aggregate evidence to audit the claims.
