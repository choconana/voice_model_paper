# Beginner Explanation Guide

Use this guide for full or guided paper readings. Assume the reader is intelligent but has no domain vocabulary. Preserve technical depth while adding the missing conceptual steps.

## Terminology glossary

Introduce terms before relying on them. Prefer a table with:

| Original term | Chinese/reader-language term | Plain definition | Role in this paper | Easily confused with |
|---|---|---|---|---|

Include domain concepts, acronyms, model names, metrics, data-split terms, statistical terms, and symbols used repeatedly. Define a term once clearly, then use it consistently. When no standard translation exists, retain the original term and explain it rather than inventing a translation.

## Abstract translation

- Reproduce the abstract's complete meaning in the user's language; do not replace it with a summary.
- Preserve sentence order when practical, all numbers, comparison targets, limitations, modal verbs, and uncertainty.
- Keep the original English term in parentheses on first use when translation could be ambiguous.
- After the translation, add a separate short section titled “用大白话说” that answers: What problem? What was done? What was found? Why care? What is the biggest caveat?

## Background ladder

Teach prerequisites in this order:

1. Familiar everyday analogy
2. Precise domain definition
3. Why the field cares
4. What earlier approaches do
5. What remains unsolved
6. Where this paper enters

Avoid dumping unrelated textbook history. Include only concepts needed to follow the paper.

## Method walkthrough

Explain the method twice:

1. Give a one-paragraph intuitive overview or pipeline.
2. Revisit each stage technically: input, operation, learned/fixed parameters, output, and connection to the next stage.

For algorithms, trace one small example through every step. For models, distinguish training from inference. For observational work, distinguish measurement from interpretation. For theoretical work, distinguish definitions, assumptions, intermediate lemmas, and conclusion.

## Formula card

For each focal equation, use this sequence:

1. **Purpose** — what question the number answers.
2. **Origin** — definition, algebraic derivation, probabilistic assumption, approximation, or cited prior method.
3. **Formula** — reproduce accurately with an equation anchor.
4. **Symbol table** — meaning, type/shape, unit, allowed range.
5. **Term-by-term reading** — explain each operation in execution order.
6. **Worked example** — substitute small values and calculate the result.
7. **Interpretation** — what high/low/zero/extreme values mean.
8. **Why this choice** — benefits and alternatives.
9. **Limitations** — assumptions, instability, edge cases, and possible misuse.

If the paper gives no derivation, say “the paper defines/adopts this formula” and identify the cited source. Never reverse-engineer a speculative derivation and present it as reported fact.

## Experiment card

Explain each major experiment with:

| Field | Content |
|---|---|
| Question | The exact hypothesis or uncertainty being tested |
| Inputs | Dataset, participants, samples, preprocessing |
| Changed variable | What differs between conditions |
| Controls | What is held fixed |
| Baselines | What the proposed approach is compared against and why |
| Split/protocol | Train/validation/test, randomization, blinding, repetitions |
| Metric | Definition, calculation, and why it matches the question |
| Result | Reported number plus plain-language meaning |
| Done well | Design choices that strengthen inference |
| Weakness | Confounder, leakage, bias, uncertainty, missing comparison |
| Improvement | A feasible revised or additional experiment |

Explain tables and figures by first stating how to read axes/rows/columns, then the main pattern, then exceptions, then whether the authors' interpretation follows.

## Dataset and artifact card

For each central dataset or artifact, check authoritative current sources and report:

- Name, creator, purpose, and canonical DOI/URL
- What one sample/record represents
- Population, domain, language, geography, time period, and inclusion criteria
- Number of independent units versus augmented or derived files
- Classes, imbalance, missing data, exclusions, and known errors
- Collection equipment/procedure and preprocessing
- Annotation instructions, annotator expertise, agreement, adjudication, and label uncertainty
- Official splits and leakage risks
- Formats, approximate download size, checksums, and required tools when available
- Public/private/request-only status and whether access was verified
- Version/date and differences from earlier versions
- License, attribution requirements, redistribution and commercial-use restrictions
- Consent, privacy, ethics approval, sensitive attributes, and intended-use restrictions
- Maintenance/contact, documentation quality, known biases, and unsuitable uses

Distinguish independent observations from augmentations. A dataset with 4,000 recordings of 1,000 underlying events has 1,000 independent events, not 4,000 independent examples.

## Critique and improvement

Pair every important criticism with a remedy:

`issue -> consequence -> evidence anchor -> proposed fix -> expected information gained`

Distinguish:

- Fatal validity threat
- Important generalization or measurement limitation
- Reproducibility gap
- Minor reporting weakness
- Future research opportunity

Praise only concrete design choices and explain what failure they prevent. Do not call a method “robust” or “effective” without identifying the tested conditions.

## Plain-language quality check

Before finishing, verify that a beginner can answer:

1. What problem is being solved?
2. Why is it difficult?
3. What goes into the method and what comes out?
4. Why should the proposed method work?
5. How was it tested?
6. What do the main numbers mean?
7. What can and cannot be concluded?
8. Where can the data/code be obtained and what uses are allowed?
