# Success criteria and verification

Fix the criteria before the final experiment. Tailor tolerances to the metric, sample size, reported uncertainty, and consequence of error.

## Four distinct verdicts

### 1. Execution reproduction

Pass only if the pipeline completes on the intended data and produces all required artifacts without unexplained missing samples, invalid values, or failed evaluation.

### 2. Protocol reproduction

Pass only if the material scientific conditions match the paper: population/data version, exclusions, split unit, leakage controls, preprocessing, model, training, model selection, metric and aggregation. If key details are inferred, label the outcome faithful reconstruction or conceptual reimplementation rather than exact rerun.

### 3. Numerical reproduction

Pass only if the preregistered primary result satisfies a preregistered equivalence rule. Prefer, in order:

1. Paper-defined confidence interval or equivalence margin.
2. Reproduced uncertainty plus a justified practical-equivalence margin.
3. A domain-justified absolute/relative tolerance when raw uncertainty is unavailable.

For bounded percentage metrics, an absolute percentage-point difference is usually clearer than relative percent error. A ±1 percentage-point margin may be a strict engineering target and ±3 points an approximate target in some classification studies, but never apply these values automatically. Explain the chosen margin.

Do not pass because one seed/fold crosses the paper value. Apply the paper's declared aggregation rule to all preregistered runs.

### 4. Conclusion reproduction

Evaluate whether the evidence supports the same scientific conclusion: ranking, effect direction, ablation claim, robustness claim, or practical implication. A matching headline number can coexist with a failed conclusion, and a numerical miss can coexist with a supported qualitative conclusion.

Use one final label:

- **Reproduced**: protocol and numerical criteria pass, with no material integrity caveat.
- **Approximately reproduced**: same claim and magnitude, but strict numerical equivalence fails or small documented deviations remain.
- **Not reproduced**: primary preregistered criterion fails.
- **Inconclusive**: missing information, high variance, or blocked validation prevents a defensible test.

## Independent verification checklist

- Recompute metrics from per-example truth and predictions, not only training logs.
- Verify formula, averaging mode, class order, thresholds, units, rounding and missing-value handling.
- Check both pooled aggregation and mean-of-run values; report the one used by the paper and label the other.
- Confirm the confusion matrix totals equal evaluated sample counts.
- Confirm every planned run completed and used the intended seed/configuration.
- Confirm no train/validation/test group overlap.
- Confirm test data did not choose hyperparameters, epoch, threshold, seed or checkpoint.
- Confirm resume state included optimizer, scheduler, scaler and RNG state; otherwise rerun or exclude.
- Report standard deviation or confidence intervals when multiple runs or bootstrap-able predictions exist.
- Retain raw predictions so metrics can be audited.

## Discrepancy table

For every primary result record:

| Claim | Paper | Reproduction | Signed difference | Uncertainty | Criterion | Verdict |
|---|---:|---:|---:|---:|---|---|

For multiple runs also show every seed/fold. Never show only the best result.

## Causal diagnosis

Rank hypotheses by expected effect and available evidence. Change one material factor at a time when feasible. Typical high-impact factors are dataset revision, group split, preprocessing, pretrained weights, label mapping, augmentation, model selection and metric aggregation. Random seeds and library numerics should not be the default explanation for a large gap without evidence.

Label each explanation as:

- **Confirmed**: controlled evidence demonstrates the effect.
- **Supported**: multiple observations are consistent, but alternatives remain.
- **Plausible**: technically credible and untested.
- **Rejected**: controlled evidence contradicts it.

