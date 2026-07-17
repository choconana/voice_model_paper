# Reproduction report template

Use the applicable sections. Keep the executive verdict concise while preserving complete audit evidence.

## Contents

1. Executive verdict
2. Bibliographic and artifact record
3. Pre-reproduction feasibility assessment
4. Target claims and success criteria
5. Data and leakage controls
6. Reproduction method
7. Code analysis and reusable archive
8. Pilot and implementation validation
9. Results comparison
10. Verification
11. Discrepancy analysis
12. Success summary
13. Limitations and next experiments
14. Reproduction package

## 1. Executive verdict

- Paper, version and target claim.
- Reproduction type: exact rerun / faithful reconstruction / conceptual reimplementation / extension.
- Main paper value versus reproduced value and difference.
- Reproduced / approximately reproduced / not reproduced / inconclusive.
- One-sentence reason and most important limitation.

## 2. Bibliographic and artifact record

- Title, authors, venue/year, DOI/arXiv/version.
- Paper, supplement, official code commit, model weights and dataset version.
- Licenses, checksums, retrieval date and local paths.

## 3. Pre-reproduction feasibility assessment

- Hard blockers and weighted score.
- GO / CONDITIONAL GO / NO-GO decision.
- Required versus available GPU/VRAM, CPU, RAM, disk, software and data.
- Estimated runtime/cost versus actual runtime/cost.
- Scope reductions or substitutions and their expected scientific impact.

## 4. Target claims and success criteria

List every target table/figure/claim, primary metric, aggregation, paper value, uncertainty, preregistered tolerance and conclusion to test.

## 5. Data and leakage controls

- Population, samples, labels, classes, exclusions and experimental unit.
- Split construction, group identifiers and leakage assertions.
- Dataset integrity, duplicates, missing/corrupt files and license restrictions.

## 6. Reproduction method

Use a protocol table:

| Component | Paper evidence | Implemented value | Status | Rationale/impact |
|---|---|---|---|---|

Status must be Reported, Derived, Changed or Unknown. Cover preprocessing, model, initialization, training, selection, seeds/folds, metric, aggregation, environment and hardware.

## 7. Code analysis and reusable archive

- Source provenance, upstream revision, license, and local modifications.
- Entry points, module inventory, call/data flow, configuration resolution, side effects, and resume semantics.
- Paper section/equation/table to code/config mapping, with Reported/Derived/Changed/Unknown/Not Implemented status.
- Reuse grades, public interfaces, input/output schemas, dependencies, coupling, extension points, and examples.
- Archive layout, manifest/checksum status, excluded external artifacts, license/secret scan, and primary run ID.
- Cold-start environment, smoke inference, tests, metric recomputation, and final archive acceptance verdict.

## 8. Pilot and implementation validation

- Shape/range/label checks.
- Tiny-subset or smoke-test outcome.
- Measured throughput and peak resources.
- Leakage and sample-count validation.
- Problems found and fixes made before freezing the full run.

## 9. Results comparison

| Experiment | Metric | Paper | Reproduction | Difference | Uncertainty | Verdict |
|---|---|---:|---:|---:|---:|---|

Show all preregistered seeds/folds, aggregate confusion matrix or other sufficient statistics, and secondary results needed to interpret the main claim. Separate primary, sensitivity and post-hoc experiments.

## 10. Verification

- Independent metric recomputation.
- Completed epochs/runs and checkpoint-selection audit.
- Train/test group intersection result.
- Prediction count versus expected count.
- Configuration and environment consistency.

## 11. Discrepancy analysis

For each material gap, distinguish confirmed, supported, plausible and rejected causes. Address data, split, preprocessing, implementation, optimization, environment and statistical variance. Quantify sensitivity results when available.

## 12. Success summary

Give separate pass/fail/inconclusive judgments for:

- Execution reproduction.
- Protocol reproduction.
- Numerical reproduction.
- Conclusion reproduction.

Do not collapse these into a single vague statement.

## 13. Limitations and next experiments

- Missing author details or inaccessible artifacts.
- External-validity limits and deployment mismatch.
- Prioritized experiments most likely to resolve uncertainty, with estimated cost.

## 14. Reproduction package

Link code, configs, environment lock, data manifest, logs, checkpoints, predictions, metric outputs, comparison tables and report. Include the archive manifest, code analysis, paper-code mapping, reuse guide and cold-start log. Include exact rerun commands where safe and practical.
