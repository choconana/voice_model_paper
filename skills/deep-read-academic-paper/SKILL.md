---
name: deep-read-academic-paper
description: Deeply read, teach, translate, and critically evaluate a single academic paper from a PDF, arXiv URL, DOI, publisher page, or pasted text. Produce beginner-readable Chinese or English reports with verified bibliographic information, a paper-structure overview, a full abstract translation, full-body translation for eligible short papers, detailed section-by-section summaries for every paper, prerequisite explanations, a terminology glossary, step-by-step equations and methods, experiment-design rationale, strengths, weaknesses, improvements, dataset access and licensing details, claim-evidence mapping, and reproduction guidance. Use for paper deep reading, 精读论文, 零基础论文解读, 论文全文翻译, 正文翻译, 章节总结, 摘要翻译, 公式拆解, 方法讲解, 实验复核, 数据集说明, critical appraisal, journal club, peer-review preparation, or reproduction planning.
---

# Deep Read Academic Paper

## Goal

Turn one paper into an evidence-traceable understanding that an intelligent reader with no field background can follow. Explain what the authors did, why each choice was made, how the calculations work, what the evidence supports, and what remains uncertain. Optimize for comprehension and rigor rather than brevity.

## Choose the reading depth

- Use **guided-standard** by default: full structured analysis plus prerequisites, terminology, intuitive examples, notation explanations, experiment rationale, and reading checkpoints.
- Use **compact** only when the user explicitly asks for a short or fast summary.
- Use **forensic** for review or reproduction: inspect every major claim, assumption, baseline, metric, ablation, statistical choice, and reproducibility dependency.
- Use **focused** when the user names a section or question: analyze that target deeply, but read enough surrounding material to avoid misinterpretation.

Do not stop for a choice unless it materially changes the task. Infer depth from the request and state the chosen mode briefly.

Read `references/beginner-explanation-guide.md` whenever the user requests a full paper reading, is unfamiliar with the field, asks for formulas/experiments/datasets to be explained, or does not specify an expertise level. Treat beginner accessibility as the default, not as permission to omit technical details.

## Acquire and ground the paper

1. Obtain the most complete authoritative version available. Prefer source text or machine-readable HTML; otherwise use the PDF. For arXiv, check the version and date. For a DOI or publisher page, verify the title, authors, venue, and publication status.
2. Read the full paper before issuing a global verdict. Include appendices and supplementary material when they contain proof details, hyperparameters, prompts, datasets, or extra results relevant to the user's question.
3. Keep location anchors while reading: page, section, equation, theorem, table, figure, or appendix identifiers.
4. Separate three evidence states in notes and output:
   - **Reported**: explicitly stated or shown by the paper.
   - **Derived**: follows from a calculation or close logical inference; show the derivation.
   - **Unverified**: plausible but not established from available material.
5. Never invent missing experimental details, citations, numerical values, or author intent. Say what is unavailable and how it limits evaluation.
6. Locate the original abstract exactly. Translate the complete abstract into the user's language when requested or in a full guided report. Preserve hedging, modality, technical scope, numerical values, and causal strength; do not silently summarize or strengthen it. Label the translation clearly and keep the original title and technical terms where useful.
7. Determine whether a full-body translation is appropriate using the policy below. Do not confuse a translation with a summary, and do not silently omit body sections that the selected scope promises to cover.

If access is incomplete, continue with the available material and mark the analysis as partial. Ask the user for the paper only when no substantive content can be obtained.

## Build the paper map

Before detailed explanation, extract:

- Research question and target setting
- Gap in prior work
- Central thesis or hypothesis
- Claimed contributions, preserving the authors' scope
- Main method or argument
- Evaluation design
- Principal findings
- Boundaries: population, dataset, task, assumptions, and deployment context

Express the paper's logic as a short chain:

`problem -> gap -> proposed idea -> mechanism -> evidence -> conclusion`

If a link in this chain is weak or absent, flag it.

Also create a paper-structure overview before explaining details. List every major section and subsection in order, state the purpose of each, and show how each part advances the argument. This overview is required even when no full-body translation is produced.

## Decide the body-translation scope

Always provide detailed section-by-section summaries in a full guided report. Treat full-body translation as an additional layer, not a replacement for section summaries.

- Produce a full-body translation when the user requests it, the main paper is short enough to remain readable (normally no more than about 8 paper pages or 7,000 English words, excluding references), complete text is available, and the supplied text or source license permits full translation.
- For a short paper, translate the title, headings, main prose, footnotes, figure and table captions, and other meaning-bearing body text. Preserve equations, symbols, citation keys, table values, and cross-references. Do not translate the bibliography entry by entry unless asked.
- For a longer paper, or when copyright/access conditions do not permit full translation, do not produce a token full translation of only the opening pages. State the reason briefly and provide a granular summary of every section and subsection instead. Translate short key passages only when useful and allowed.
- If length is borderline, prefer a complete, careful section summary over a rushed or truncated translation. A user may explicitly request a different threshold.
- Do not infer permission merely because a paper is freely readable. Full translation is appropriate when the user supplied the text, the work is public domain, or an applicable open license permits adaptation/translation. Otherwise follow applicable quotation and copyright limits.

For each section or subsection, the detailed summary must cover, where present: its purpose, question, central claims, reasoning steps, methods or equations introduced, evidence used, conclusion, transition to the next section, and material caveats. Avoid one-sentence summaries for technically substantive sections. When a full-body translation is included, add a clearly labeled plain-language section summary after each translated major section.

## Perform the deep reading

### Context and novelty

Explain the minimum background needed to understand the paper. Distinguish a genuinely new idea from a new combination, implementation, dataset, scale-up, or evaluation. Do not judge novelty from the paper alone when the request requires external comparison; inspect the cited closest work and current authoritative sources.

### Method and argument

Reconstruct the method as an executable conceptual pipeline: inputs, transformations, learned or estimated components, objective, outputs, and inference procedure. Identify design choices and their stated rationale.

For equations:

1. State what problem the equation or calculation solves and why that quantity is needed.
2. Explain where the formula comes from: definition, derivation, approximation, prior method, or design choice. Do not claim a derivation if the paper only defines it.
3. Define every symbol, shape, unit, subscript, superscript, operator, index, and range needed for the focal equation.
4. Read the formula aloud in plain language and explain the information flow term by term.
5. Explain why this computation was selected over obvious alternatives and what behavior it encourages.
6. Work through a small numerical or conceptual example when possible.
7. State assumptions, edge cases, failure modes, and how to interpret larger, smaller, zero, or extreme values.
8. Connect the result back to the pipeline, experiment, or claim it supports.
9. Check consistency between equations, prose, algorithms, tables, and implementation details.

For theoretical papers, reconstruct premises, lemmas, proof dependencies, and the exact scope of the conclusion. Identify where sufficient conditions may be mistaken for necessary ones.

### Experiments and evidence

Explain every major experiment as a designed test, not just a result table:

1. State the question or hypothesis being tested.
2. Identify the changed variable, controlled factors, data split, comparison groups, baseline, metric, and success criterion.
3. Explain why this design and metric are appropriate, and what alternative explanation they attempt to rule out.
4. Walk through the procedure from input to reported number.
5. Interpret the result in plain language before evaluating it.
6. State what was done well, what remains uncontrolled or ambiguous, and a concrete improved experiment.

For each major claim, locate the evidence and test whether it is adequate. Inspect:

- Dataset provenance, selection, splits, leakage risk, and representativeness
- Baseline strength, tuning fairness, compute/data parity, and missing obvious comparisons
- Metrics, aggregation, uncertainty, statistical tests, effect sizes, and multiple comparisons
- Ablations and whether they isolate the claimed mechanism
- Robustness, sensitivity, distribution shifts, negative results, and failure cases
- Whether tables and figures support the prose without cherry-picking
- Whether empirical gains are practically meaningful, not merely numerically positive

Use `references/evaluation-rubric.md` for a forensic audit or whenever the evidence quality is central.

### Datasets and artifacts

For every important dataset, benchmark, codebase, model, or supplement, provide a compact dataset/artifact card covering what it contains, its unit of observation, population/domain, size and class balance, collection and preprocessing, annotation process, official splits, public access status, canonical URL/DOI, version, file size/format, license, commercial-use restrictions, consent/privacy or ethics information, known biases, maintenance status, and missing documentation. Verify current access and license from the authoritative repository rather than copying an outdated paper claim.

### Reproducibility

List the minimum ingredients needed to reproduce the central result: code/data access, preprocessing, environment, hardware, training procedure, hyperparameters, random seeds, evaluation protocol, and expected resource cost. Distinguish exact reproduction from conceptual reimplementation.

## Calibrate the critique

Prioritize weaknesses that could change the conclusion. For each material concern, state:

1. What is wrong or uncertain.
2. Where it appears in the paper.
3. Why it matters.
4. What evidence or experiment would resolve it.

Do not manufacture criticism for balance. Distinguish fatal threats, important limitations, minor presentation issues, and open research questions. Apply the appropriate checklist from `references/evaluation-rubric.md` for empirical, theoretical, qualitative, review, or benchmark papers.

## Produce the report

Write in the user's language; default to Chinese for Chinese requests. Prefer coherent explanation over a page-by-page paraphrase. Use the following structure unless the request calls for another format:

1. **一句话判断** — the paper's idea, result, and biggest caveat
2. **论文信息** — title, authors, venue/status, year/version, link or identifier
3. **论文正文结构概览** — ordered section/subsection map, each part's purpose, and the argument flow
4. **摘要全文翻译** — faithful complete translation, followed by a short plain-language restatement
5. **正文全文翻译或翻译范围说明** — full translation for eligible short papers; otherwise explain the length/license decision
6. **正文逐节细致总结** — cover every section and substantive subsection; include a plain-language summary even when that section was fully translated
7. **名词术语清单** — original term, translation, beginner definition, role in this paper, common confusion
8. **零基础背景课** — prerequisites, problem setting, gap, and closest conceptual alternatives
9. **论文逻辑地图与贡献拆解** — problem-to-conclusion chain; claimed versus supported contributions
10. **方法精读** — pipeline, why each component exists, key equations/algorithms, assumptions, and examples
11. **实验逐项详解** — hypothesis, design, controls, baselines, metrics, procedure, result, strengths, weaknesses, and improvements
12. **数据集与开放资源卡** — content, collection, labels, splits, access, version, license, restrictions, ethics, and biases
13. **主张—证据矩阵** — claim, evidence anchor, support strength, and caveat
14. **局限、反例与改进方案** — conclusion-changing issues first; pair each issue with an actionable fix
15. **复现路线** — dependencies, ordered steps, risks, and rough resource requirements when supported
16. **带走的知识与待追问问题** — durable insights, author questions, journal-club prompts, and future work

Use compact tables for exact mappings. Anchor important interpretations to section/page/equation/table/figure. If page numbering is unreliable, cite section and object identifiers instead.

End with a calibrated verdict using one of: **strongly supported**, **supported with important caveats**, **suggestive**, **insufficiently supported**, or **cannot assess from available material**. Explain the verdict in one paragraph; do not reduce the paper to an arbitrary numeric score unless the user requests scoring.

## Quality gate

Before responding, verify that:

- Every major claimed contribution appears in the claim-evidence audit.
- Reported facts are distinguishable from interpretation.
- Equations are explained in the context of the method, not in isolation.
- Every focal equation defines all symbols, explains its origin and purpose, and includes an example when feasible.
- The full abstract translation preserves the authors' level of certainty and is distinguishable from the plain-language summary.
- The paper-structure overview covers every major section and explains the argument flow.
- The body-translation decision follows the length, access, and licensing policy and is stated explicitly when no full translation is produced.
- Every substantive section and subsection has a detailed summary; a full translation does not replace these summaries.
- A promised full-body translation covers all meaning-bearing main-body content without silently truncating later sections.
- Essential terminology is defined before it is relied upon.
- Every major experiment explains why it was designed that way, what it tests, what it does well, what it misses, and how to improve it.
- Every important dataset or artifact states current access, canonical location, version, license, use restrictions, and known representativeness limits.
- Experimental comparisons account for fairness and uncertainty where possible.
- The conclusion does not exceed the paper's population, task, data, or assumptions.
- Missing information and access limitations are explicit.
- The report teaches the paper rather than merely restating its abstract.
