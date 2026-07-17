# Code analysis, reuse, and archival standard

Analyze code throughout the reproduction, not only at handoff. The archive must let a future user understand what implements the paper, reproduce the result, and reuse suitable components without reconstructing hidden context.

## Contents

1. Preserve source provenance
2. Produce a code architecture analysis
3. Map the paper to code
4. Extract reusable components deliberately
5. Build a standard reproduction archive
6. Create the archive manifest
7. Sanitize before archiving
8. Perform cold-start verification
9. Archive acceptance criteria

## 1. Preserve source provenance

Keep author code distinguishable from reproduction changes. Record:

| Source | Origin URL/path | Revision/version | License | Local location | Modifications |
|---|---|---|---|---|---|

Prefer one of these patterns:

- Keep official code at a pinned commit and store reproduction changes as patches or commits.
- Store an immutable `vendor/` snapshot plus a machine-readable revision record.
- For a clean-room implementation, state that no author code was used and cite the paper sections used for reconstruction.

Do not copy code or model weights into the archive when their license does not permit redistribution. Store retrieval instructions, version identifiers, checksums, and required acceptance steps instead.

## 2. Produce a code architecture analysis

Create `docs/code-analysis.md` with:

- Entry points for data preparation, training, evaluation, inference, and report generation.
- Module inventory: purpose, important classes/functions, inputs, outputs, side effects, and generated artifacts.
- End-to-end call and data flow from raw input to reported metric.
- Configuration resolution: defaults, config files, CLI overrides, environment variables, and final resolved values.
- State and recovery behavior: cache keys, checkpoints, optimizer/scheduler/scaler/RNG state, atomicity, and resume limitations.
- Dependency boundaries: framework, custom extensions, external binaries, services, and hardware-specific paths.
- Known defects, compatibility patches, unimplemented paper details, and scientific impact.

Link to concrete files and functions. Include line numbers when stable; otherwise use symbols plus revision identifiers so links do not silently become misleading.

Use a compact module table:

| Module/symbol | Role | Inputs | Outputs | Called by | Side effects | Reuse grade |
|---|---|---|---|---|---|---|

Assign reuse grade:

- **A — Generic**: stable interface, tested independently, no paper/data coupling.
- **B — Adaptable**: reusable after documented configuration or adapter changes.
- **C — Coupled**: tied to this dataset, label schema, filesystem, experiment, or undocumented assumptions.
- **D — Archival only**: obsolete, failed, unsafe, or retained solely for audit history.

## 3. Map the paper to code

Create `docs/paper-code-mapping.md`. Map every material method and evaluation claim to implementation evidence:

| Paper section/equation/table | Requirement | Code/config location | Status | Verification |
|---|---|---|---|---|

Use Reported, Derived, Changed, Unknown, or Not Implemented for status. Cover:

- Data inclusion, labels, grouping, splits, and leakage prevention.
- Preprocessing and augmentation order.
- Architecture, tensor shapes, initialization, loss, optimization, scheduler, stopping, and checkpoint selection.
- Metric formula, thresholds, class order, aggregation, uncertainty, and final table generation.

If one requirement is spread across modules, link all relevant locations. If code behavior conflicts with prose, report the conflict rather than choosing silently.

## 4. Extract reusable components deliberately

Do not refactor scientific behavior during the frozen primary experiment unless required to fix a verified defect. After validation, isolate reusable components behind explicit functions, classes, CLIs, or configuration schemas while preserving a regression comparison against the validated output.

Create `docs/reuse-guide.md` containing:

- Intended reusable tasks and non-goals.
- Public entry points and minimal CLI/API examples.
- Input schema, units, shapes, dtypes, label expectations, output schema, and exceptions.
- Required and optional dependencies, device support, expected resource use, and version constraints.
- Paper/data-specific assumptions that require adapters.
- Extension points for a new dataset, model, preprocessing method, metric, or split policy.
- A migration example using synthetic or redistributable sample data.

Avoid hard-coded absolute paths, implicit current-working-directory assumptions, hidden downloads, global mutable state, and library defaults that alter scientific behavior across versions.

## 5. Build a standard reproduction archive

Use this logical layout when practical; adapt names to the repository without duplicating large artifacts:

```text
reproduction-package/
├── src/                         # maintained reproduction implementation
├── vendor/                      # optional pinned upstream snapshot or patch references
├── configs/                     # paper, derived, sensitivity, and resolved run configs
├── scripts/                     # stable preparation/train/evaluate/infer entry points
├── environment/                 # lockfiles, driver/framework and hardware inventory
├── docs/
│   ├── code-analysis.md
│   ├── paper-code-mapping.md
│   ├── reuse-guide.md
│   └── reproduction-report.md
├── artifacts/
│   ├── manifests/               # sample IDs, groups, splits, exclusions, checksums
│   ├── metrics/                 # result JSON/CSV, confusion matrices, uncertainty
│   ├── predictions/             # per-example truth and prediction where permitted
│   ├── logs/                    # immutable primary-run and validation logs
│   └── checkpoints/             # weights or retrieval/checksum records
├── tests/                       # unit, integration, leakage and metric tests
├── examples/                    # small licensed/synthetic smoke-test inputs
├── archive-manifest.json
└── archive-inventory.md
```

Do not require raw datasets or large caches inside the archive. Prefer manifests, download/reconstruction instructions, immutable IDs, versions, checksums, and license notes. Separate primary-run artifacts from exploratory and post-hoc outputs.

## 6. Create the archive manifest

Generate `archive-manifest.json` with at least:

```json
{
  "archive_schema_version": 1,
  "paper_id": "DOI, arXiv ID, or stable local identifier",
  "created_at_utc": "ISO-8601 timestamp",
  "code_revision": "commit or snapshot identifier",
  "primary_run_id": "stable run identifier",
  "files": [
    {
      "path": "relative/path",
      "size_bytes": 0,
      "sha256": "hex digest",
      "role": "source|config|environment|manifest|log|prediction|metric|checkpoint|documentation",
      "origin": "generated|author|dataset-provider|third-party",
      "license": "SPDX identifier, custom identifier, or NOT-REDISTRIBUTED"
    }
  ]
}
```

Use relative paths and SHA-256 for archived files. For deliberately external large artifacts, store a record containing expected name, size, checksum, origin, license, retrieval procedure, and reason for exclusion. Do not include the manifest's own checksum inside itself.

Create `archive-inventory.md` as the human-readable index: what is included, what is external, which run is primary, approximate sizes, licenses, and the shortest verified route to reproduce or infer.

## 7. Sanitize before archiving

- Scan source, configs, logs, notebooks, shell history, and metadata for credentials, tokens, private URLs, usernames, personal paths, and personal data.
- Remove transient caches, temporary files, editor state, compiled objects, duplicate checkpoints, and unrelated exploratory outputs unless needed for audit.
- Preserve failed runs only in a clearly labeled audit area with reason and scientific status.
- Replace machine-specific absolute paths with documented parameters; retain the original resolved config separately when needed for provenance.
- Verify every included dependency, dataset sample, code file, and weight can legally be redistributed.
- Preserve line endings and text encoding consistently; record platform-specific requirements.

Never delete the user's only copy while cleaning. Build the archive by copying or packaging selected files into a new, validated location.

## 8. Perform cold-start verification

Test the archive from a new temporary or clean location that cannot accidentally import the working tree. Record commands, environment, start/end time, exit status, and output checksums in `artifacts/logs/cold-start-verification.*`.

At minimum verify:

1. Manifest paths exist and SHA-256 checksums match.
2. Environment installation or environment validation follows only archived instructions.
3. Main CLIs expose help and resolve configuration without the original current working directory.
4. Unit tests and leakage/metric tests pass.
5. A redistributable or synthetic example completes preprocessing and inference.
6. A checkpoint loads and produces the expected smoke-test output, or its external retrieval/checksum procedure succeeds.
7. The primary metric can be recomputed from archived predictions and matches the report within rounding tolerance.

If full training is too costly, do not repeat it merely for cold-start testing; verify a short deterministic path and document how the archived primary artifacts link to the full run.

## 9. Archive acceptance criteria

Call the code archive **reusable and verified** only when:

- Source provenance and licenses are complete.
- Paper-to-code mapping covers every primary claim.
- Public entry points, schemas, dependencies, and coupling are documented.
- Primary results trace to immutable configuration, logs, predictions, and code revision.
- Manifest integrity passes.
- No secrets or prohibited artifacts remain.
- Cold-start smoke inference and independent metric recomputation pass.

Otherwise label it **archived with limitations** and list each missing acceptance item.
