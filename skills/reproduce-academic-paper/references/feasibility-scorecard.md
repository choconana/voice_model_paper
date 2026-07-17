# Pre-reproduction feasibility gate

Use this scorecard as a decision aid, not as a substitute for scientific judgment. Complete it before full training.

## Hard blockers

Return **NO-GO** for the requested scope when any unresolved blocker applies:

- Required data or labels are unavailable and no valid substitute answers the same claim.
- License, consent, privacy, export, or usage restrictions prohibit the work.
- The target metric or experimental population cannot be identified.
- Minimum hardware cannot execute even a representative pilot and no approved alternative exists.
- Estimated time, storage, or monetary cost exceeds the authorized budget.
- A safety-critical result cannot be validated to the required standard.

Convert to **CONDITIONAL GO** only when a concrete mitigation exists and its scientific impact is disclosed.

## Weighted scorecard

Award partial points with evidence. Record `score / maximum`, evidence, risk, mitigation, and confidence for every row.

| Area | Max | Full-credit evidence |
|---|---:|---|
| Target specification | 10 | Exact paper version, claim, table/figure, metric and scope identified |
| Data and labels | 20 | Available, complete, readable, versioned, licensed; sample counts and checksum verified |
| Code/config/weights | 10 | Runnable official artifacts pinned to a revision, or method sufficiently specified for reconstruction |
| Evaluation protocol | 15 | Splits, grouping, exclusions, metric, aggregation, repetitions and selection rule are reproducible |
| Compute resources | 15 | VRAM, RAM, CPU, disk and runtime fit available hardware with headroom |
| Software environment | 10 | Compatible OS, drivers, framework and system dependencies can be isolated and locked |
| Budget and operations | 10 | Download, runtime, checkpoint storage, energy/cloud cost and recovery plan fit authorization |
| Legal, privacy and safety | 10 | License and data handling permit the intended reproduction and publication |

Decision bands, provided no hard blocker remains:

- **GO (75–100)**: start the frozen protocol after a successful pilot.
- **CONDITIONAL GO (55–74)**: proceed only with named mitigations and label the reproduction type accordingly.
- **NO-GO (0–54)**: stop the full run; deliver a blocker report and the minimum experiment that could unblock it.

## Resource inventory

Record actual commands or system evidence for:

- GPU name, count, compute support and usable VRAM.
- CPU model/core count and required instruction sets.
- Available RAM and page-file/swap policy.
- Free disk at dataset, cache, checkpoint and temporary-output locations.
- OS, driver, CUDA/ROCm, compiler, Python and framework versions.
- Network/download limitations and credentials.

Estimate storage as:

`raw data + extracted data + feature cache + checkpoints × retained checkpoints + logs/predictions + 20% headroom`

Estimate runtime from a representative pilot rather than FLOPs alone:

`measured seconds per step × steps per epoch × epochs × runs/folds × safety factor`

Use a safety factor of at least 1.2 for stable local runs and higher for untested pipelines. Include preprocessing and evaluation time. Report peak measured VRAM/RAM and elapsed time after completion so later users can recalibrate.

## Dataset readiness checks

- Verify archive integrity and expected file count.
- Create a manifest with stable sample IDs, paths, labels, groups and exclusions.
- Inspect missing, corrupt, silent, truncated and duplicate examples.
- Compare class/cohort/group counts with the paper.
- Identify the true experimental unit. Multiple views, augmentations, devices, clips, visits, or derivatives of one source must share a group when appropriate.
- Verify that preprocessing does not use statistics from validation/test data.

## Feasibility output

Produce a short report containing:

1. Target and reproduction type.
2. Hard-blocker status.
3. Score table and total.
4. Available versus required hardware/software/data.
5. Estimated wall time, disk, peak memory, and monetary cost.
6. GO / CONDITIONAL GO / NO-GO decision.
7. Conditions, reduced-scope fallback, and information still needed.

