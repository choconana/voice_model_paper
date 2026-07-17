# Evaluation Rubric

Load only the sections relevant to the paper and task.

## Contents

- Universal claim-evidence audit
- Empirical and computational studies
- Theoretical papers
- Qualitative and observational studies
- Reviews and meta-analyses
- Dataset and benchmark papers
- Evidence-strength labels

## Universal claim-evidence audit

For each central claim, record:

| Field | Question |
|---|---|
| Claim | What exactly is asserted, with scope and comparator preserved? |
| Evidence anchor | Which section, equation, theorem, table, figure, or appendix supports it? |
| Evidence type | Theoretical, experimental, observational, qualitative, or citation-based? |
| Directness | Does the evidence measure the claim directly or through a proxy? |
| Alternatives | What competing explanation is not ruled out? |
| Boundary | Under which data, population, assumptions, task, and resources does it hold? |
| Resolution | What additional test would most change confidence? |

Audit abstract and conclusion claims especially carefully; they often broaden beyond the measured setting.

## Empirical and computational studies

### Design

- Is the design capable of answering the stated question?
- Are train, validation, and test roles cleanly separated?
- Could preprocessing, near-duplicates, temporal overlap, subject overlap, or benchmark contamination cause leakage?
- Are sample size, stopping rules, exclusions, and missing data handling disclosed?
- For causal language, are intervention, randomization, identification assumptions, and confounder control adequate?

### Comparisons

- Are the strongest relevant baselines included?
- Are baselines tuned with comparable effort and information?
- Are data, compute, parameter count, retrieval corpus, augmentation, and test-time budget comparable?
- Does the proposed method include hidden advantages unavailable to baselines?
- Is improvement measured against a meaningful reference rather than a weak straw baseline?

### Measurement and statistics

- Does the metric represent the intended construct and real-world cost?
- Is the aggregation method appropriate across samples, tasks, groups, or seeds?
- Are variance, confidence intervals, effect sizes, and number of independent runs reported?
- Are statistical assumptions checked and multiple testing handled?
- Is the unit of analysis correct, avoiding pseudoreplication?
- Is the result practically meaningful at its uncertainty level?

### Mechanism and robustness

- Do ablations isolate one component at a time and retain comparable tuning?
- Could scale, extra data, or compute explain the gain instead of the claimed mechanism?
- Are sensitivity analyses performed over important hyperparameters and design choices?
- Are distribution shift, subgroup behavior, adversarial cases, and failure modes evaluated?
- Do qualitative examples reflect the full distribution or only selected successes?

## Theoretical papers

- Define the theorem's premises, quantifiers, asymptotic regime, and conclusion exactly.
- Map each lemma to the proof step it enables.
- Check existence, regularity, independence, boundedness, smoothness, and identifiability assumptions.
- Look for hidden division-by-zero, boundary, measurability, convergence, and interchange-of-limit issues.
- Distinguish sufficient conditions from necessary conditions.
- Determine whether the theorem explains the practical regime used in experiments.
- Test the statement on small, degenerate, and adversarial examples.
- Separate proof correctness from the significance or novelty of the result.

## Qualitative and observational studies

- Is sampling appropriate and are inclusion/exclusion choices transparent?
- Is saturation or adequacy justified rather than asserted?
- Are interview, coding, and analysis procedures documented?
- Were multiple coders, reflexivity, triangulation, member checking, or audit trails used where appropriate?
- Are quotations representative and connected transparently to themes?
- Could selection, recall, interviewer, measurement, survivorship, or reporting bias explain the pattern?
- Are association and causation clearly separated?
- Is transferability bounded to the studied setting and population?

## Reviews and meta-analyses

- Was a protocol or preregistration specified?
- Are databases, search strings, dates, language limits, and grey literature coverage adequate?
- Are screening, deduplication, inclusion criteria, and extraction reproducible?
- Was risk of bias assessed with a suitable framework?
- Are heterogeneous studies combined appropriately?
- Are fixed/random effects choices, dependence, publication bias, sensitivity, and moderator analyses justified?
- Does certainty of evidence match the conclusions?

## Dataset and benchmark papers

- Is the target construct operationalized clearly?
- Are collection, consent, licensing, privacy, and annotation procedures documented?
- Are annotator population, instructions, agreement, adjudication, and label uncertainty reported?
- Are splits independent and resistant to shortcut learning or contamination?
- Does the benchmark reward the intended capability rather than artifacts or memorization?
- Are demographic, geographic, temporal, and domain skews characterized?
- Is benchmark saturation or adaptive overfitting likely?
- Are maintenance, versioning, deprecation, and known-use restrictions specified?

## Evidence-strength labels

Use labels comparatively, not as automatic scores:

- **Strong**: direct evidence, appropriate design, credible comparisons, uncertainty addressed, and plausible alternatives substantially ruled out.
- **Moderate**: relevant evidence with one or more important but non-fatal limitations.
- **Weak**: indirect, underpowered, poorly controlled, or incomplete evidence; alternatives remain plausible.
- **Contradicted**: available evidence materially conflicts with the claim.
- **Not assessable**: necessary information or artifact is unavailable.

Always pair a label with a concise reason and an evidence anchor.
