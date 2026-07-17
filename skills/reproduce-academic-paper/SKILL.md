---
name: reproduce-academic-paper
description: Evaluate, plan, implement, audit, verify, archive, reuse, and report an academic-paper reproduction from a PDF, DOI, repository, dataset, or local source. Use for 论文复现、实验复现、baseline 重跑、无源码重实现、复现条件评估、数据与硬件可行性审计、复现代码分析、论文与代码映射、代码归档与复用、结果对比、失败归因、复现报告和 reproducibility audit, especially when Codex must decide whether data, code, compute, software, metrics, licenses, and time are sufficient before running experiments.
---

# Reproduce Academic Paper

Reproduce claims, not merely code execution. Separate facts stated by the paper from inferred choices, protect evaluation integrity, and make the final verdict traceable to artifacts.

## Required references

Read the following before acting:

- [feasibility-scorecard.md](references/feasibility-scorecard.md) before approving or starting a reproduction.
- [success-and-verification.md](references/success-and-verification.md) before fixing success criteria or evaluating results.
- [code-analysis-and-archive.md](references/code-analysis-and-archive.md) when inspecting, implementing, modifying, packaging, or handing off reproduction code.
- [report-template.md](references/report-template.md) before creating the final report.

## Workflow

### 1. Define the target

Identify the exact paper version, target table/figure/claim, dataset version, task, metric, and comparison scope. Do not accept “reproduce the paper” as an executable target when the paper has many experiments; propose a prioritized target set.

Classify the work:

- **Exact rerun**: author code, data, configuration, and compatible environment are available.
- **Faithful reconstruction**: code is absent or incomplete, but the method can be reconstructed without changing its scientific meaning.
- **Conceptual reimplementation**: important choices must be inferred; useful for auditing the claim but not an exact reproduction.
- **Extension**: data, model, or protocol is intentionally changed. Never report an extension as a reproduction.

Record why the selected paper is worthwhile: novelty, practical value, data access, measurable claims, and manageable resource cost.

### 2. Build a source and evidence ledger

Acquire the primary paper, supplementary material, official repository, dataset page, licenses, errata, and cited implementation details. Prefer authoritative sources. Record versions, URLs or local paths, release dates, commits, archive identifiers, checksums when available, and retrieval date.

For every experimental choice, assign one status:

- **Reported**: directly stated in a primary source; cite its location.
- **Derived**: inferred because the source is incomplete; state reasoning and plausible alternatives.
- **Changed**: intentionally differs because of compatibility, resource, or scope constraints; explain expected impact.
- **Unknown**: cannot be established; include it in the uncertainty analysis.

Never silently fill missing hyperparameters with library defaults.

### 3. Run the feasibility gate before expensive work

Use [feasibility-scorecard.md](references/feasibility-scorecard.md). Inspect rather than assume:

- Data availability, completeness, format, size, label quality, version, checksum, and license.
- Code availability, commit health, configuration, pretrained weights, and custom operators.
- Hardware: CPU features, GPU model and compute capability, VRAM, RAM, disk, expected runtime, energy or cloud cost.
- Software: OS, drivers, CUDA/ROCm, framework versions, package conflicts, compiler and system dependencies.
- Evaluation: split definition, grouping unit, leakage risk, metric implementation, aggregation, seeds, repetitions, and statistical uncertainty.
- Operational constraints: download time, training budget, credentials, privacy, safety, and output storage.

Estimate peak resources from the paper and artifacts, then confirm with a small smoke benchmark when possible. Do not launch the full experiment before producing a **GO**, **CONDITIONAL GO**, or **NO-GO** decision and listing blockers.

When data cannot legally or technically be obtained, stop at a reproduction plan or use an explicitly labeled proxy experiment. Do not fabricate results.

### 4. Freeze the protocol and success criteria

Write a protocol specification before inspecting final test performance. Include:

- Experimental unit, inclusion/exclusion rules, train/validation/test construction, and leakage controls.
- Preprocessing, model architecture, initialization, optimizer, scheduler, loss, batch size, epochs, stopping rule, and precision.
- Seeds, number of runs/folds, model-selection rule, checkpoint policy, and failure-recovery policy.
- Primary and secondary metrics, label order, metric aggregation, uncertainty estimate, and paper baseline.
- Exact numerical success rule and qualitative claim being tested.

Use [success-and-verification.md](references/success-and-verification.md). Define execution, protocol, numerical, and conclusion reproduction separately. Never choose the tolerance after seeing results.

If a paper mixes terms such as “five-fold” and “90/10 split,” describe the chosen interpretation and test plausible alternatives when budget allows.

### 5. Implement for auditability

Keep data preparation, feature caching, training, evaluation, and reporting separable. Prefer machine-readable configuration and outputs. Preserve:

- Dataset manifest and group identifiers.
- Environment and hardware inventory.
- Resolved configuration, code revision, seeds, logs, checkpoints, per-example predictions, and confusion matrices where appropriate.
- Partial outputs and failure records needed to diagnose interrupted runs.

Make caches resumable. Make checkpoint writes atomic. A resumed run is valid only if all scientifically relevant state is restored, including optimizer, scheduler, scaler, epoch, and random-number state. Otherwise label it as a changed recovery protocol or rerun it cleanly.

Follow [code-analysis-and-archive.md](references/code-analysis-and-archive.md). Maintain a paper-to-code map while implementing, document entry points and data flow, isolate reusable components from paper-specific glue, and record every author-code patch. Use stable configuration rather than hidden constants or machine-specific absolute paths.

Do not modify unrelated user files. Do not download large artifacts or start costly jobs beyond the requested scope without making the cost clear.

### 6. Pilot before the full run

Run increasingly strong checks:

1. Parse a few raw examples and confirm labels, units, shapes, ranges, and class mapping.
2. Overfit a tiny subset when appropriate; failure often reveals pipeline or loss bugs.
3. Run one short train/evaluation cycle and measure time, memory, throughput, and output validity.
4. Confirm that train and test groups do not overlap.
5. Compare parameter count, tensor shapes, sample counts, and a trivial baseline with paper expectations.

Update the feasibility decision if the pilot contradicts resource estimates. Fix implementation defects before the full run, but do not tune against the test set.

### 7. Execute the frozen experiment

Run the preregistered seeds or folds. Use validation data only for model selection when the paper does so. Do not report the best seed as the main result unless that is the paper's declared aggregation rule.

After crashes, distinguish:

- **Exact resume**: all state restored; continue and record the interruption.
- **Partial resume**: some state reset; exclude from the main comparison or rerun cleanly.
- **Restart**: train from scratch with the same frozen protocol.

Keep sensitivity analyses separate from the primary run. Label post-hoc experiments explicitly.

### 8. Verify independently

Before interpreting results:

- Recompute the primary metric from raw predictions or confusion matrices using an independent path.
- Verify sample counts, class order, exclusions, group leakage, folds, seeds, and completed epochs.
- Check that the reported checkpoint matches the selection rule.
- Compare stored configuration with the frozen protocol.
- Audit NaNs, duplicate samples, missing files, failed batches, and suspiciously high scores.

Treat a successful program exit as execution success only, not scientific reproduction success.

### 9. Compare and diagnose

Create a table containing paper value, reproduced value, signed and absolute difference, relative difference when meaningful, run-level values, uncertainty, and verdict. Match the paper's metric scale and aggregation exactly.

Analyze discrepancies in this order:

1. Data/version/cohort and inclusion rules.
2. Split, grouping, leakage, and evaluation implementation.
3. Preprocessing and label mapping.
4. Architecture, initialization, loss, optimization, and stopping.
5. Software/hardware numerical differences.
6. Random variation and limited sample size.

Separate evidence-backed causes from hypotheses. Use controlled sensitivity experiments for high-impact unknowns; do not present speculative explanations as findings.

### 10. Deliver the reproduction package

Follow [report-template.md](references/report-template.md). At minimum deliver:

- Pre-reproduction feasibility decision and actual-versus-estimated resource use.
- Reproduction type and complete protocol, distinguishing Reported/Derived/Changed/Unknown.
- Paper-versus-reproduction result table with uncertainty.
- Success verdict at all four levels.
- Discrepancy analysis, limitations, and prioritized next experiments.
- Code architecture analysis and paper-to-code mapping with clickable file/function locations.
- Reuse guide listing stable APIs, inputs/outputs, assumptions, dependencies, coupling, and examples.
- Versioned archive inventory containing source provenance, patches, configuration, manifests, logs, predictions, results, environment records, licenses, and checksums.
- Cold-start verification showing the archived package can run from a clean location without undocumented local state.

Lead with the outcome. Preserve negative and inconclusive results. State what was not reproduced.

## Guardrails

- Never leak related samples, subjects, recordings, scenes, documents, or time windows across splits.
- Never tune on the final test set or select a favorable seed/fold post hoc.
- Never equate “same trend,” “one fold reached it,” or “code ran” with numerical reproduction.
- Never compare ordinary accuracy with balanced accuracy, macro-F1 with micro-F1, or mean-of-folds with pooled predictions without explaining the difference.
- Never hide missing details, failed runs, hardware substitutions, excluded samples, or recovery-state changes.
- Never claim exact reproduction when author artifacts or key protocol details are unavailable.
- Never archive credentials, private data, restricted datasets, unlicensed weights, machine-specific caches, or undocumented binary artifacts.
- Never call an archive reusable until its documented smoke test succeeds from a clean location.

