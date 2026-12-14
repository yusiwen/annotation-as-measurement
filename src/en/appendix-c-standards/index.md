<!-- status: draft -->

# Appendix C — Standards and regulation, indexed

> **Thesis**: A standard can tell you which steps ought to exist. It cannot tell you how well they were done, and citing it as if it could is the most common fake citation in an acceptance clause.
>
> **What this appendix delivers**: what each of four texts governs and does not govern, how to cite each one, and three rules for citing at all.

## Citation discipline

**"Should" is not "was done".** The scope clause of GB/T 42755-2023 says which stages a labelling process ought to contain; the standard does not record whether they happened on your project. A clause may say the work was organised according to its process. It may not say the work "complies with GB/T 42755-2023" — that claim needs an audit you have not had.

**Standards set no thresholds.** By their own scope clauses, none of the four texts below states a κ value, a sample width, or an acceptable abstention rate — on the GB/T 42755 side this appendix checked only the number, the title, the dates and the scope, not the clause numbers in the body, which is rule three above in action. The 0.667 line, the ±0.05 width and the 245 items come from this book and from Krippendorff's convention (Ch. 9, 11), not from any clause. When a threshold goes into a delivery note, label it a target and write the reason next to it.

**When unsure of a clause number or a version, write less.** "The AI Act's requirements on training-data quality" cannot be wrong. "Article 10(3)(b)" can, and one wrong sub-clause invalidates the paragraph and casts doubt on the correct citations beside it. A missing number costs you precision; a wrong number costs you the paragraph.

## GB/T 42755-2023, *Artificial intelligence — Code of practice for data labeling of machine learning*

**What it governs.** The framework and process for labelling data used in machine learning, in the Chinese national standards system. Recommended rather than mandatory (the GB/T prefix marks that), published 2023-05-23, in force 2023-12-01, under technical committee TC28 with subcommittee TC28SC42 (artificial intelligence) executing. Its scope clause promises a framework and a process; it promises no effect.

**How to cite it.** Full title and both dates the first time, the number thereafter:

> Labelling for this batch was organised according to GB/T 42755-2023, *Artificial intelligence — Code of practice for data labeling of machine learning* (published 2023-05-23, in force 2023-12-01).

**What it does not cover.** It does not judge whether your class criteria are any good, does not set a coefficient threshold, does not classify abstentions, and says nothing about sampling. Being recommended, it carries no force of its own: making it bind a supplier means writing that sentence into the contract yourself, and turning it into a check that can return non-zero (Ch. 14).

## ISO/IEC 5259-1 to -5

**What it governs.** Data quality for analytics and machine learning, in five parts that were not all published in the same year — so cite the year per part:

| Part | Focus | Year |
|---|---|---|
| 5259-1 | concepts, terminology, examples | 2024 |
| 5259-2 | data quality measures | 2024 |
| 5259-3 | data quality management requirements and guidance (a DQMS) | 2024 |
| 5259-4 | data quality process framework | 2024 |
| 5259-5 | data quality governance framework | 2025 |

**How to cite it.** Requirements go to Part 3, measures to Part 2, process to Part 4:

> A data quality management record is kept following ISO/IEC 5259-3:2024; measures follow ISO/IEC 5259-2:2024.

Part 3 states in its own scope that it defines no detailed process, methods or metrics. Cite it for "there is a management record", not for a particular measure.

**What it does not cover.** 5259-4 gives organisational guidance on the annotation process; it does not say how to fix the unit, write the criterion, or construct the blinding — those three are GB/T 42755 and Chapters 4 to 10 of this book. It also sets no pass mark and gives no measurable definition of "representative".

## *National Vocational Skill Standard for Artificial Intelligence Trainers* (2021 edition, China)

**What it governs.** Occupational definition, grade structure and examination weighting. Occupation code 4-04-05-05, issued jointly by the Ministry of Human Resources and Social Security and the Ministry of Industry and Information Technology, published 2021-10-21 as 人社厅发〔2021〕81号. The occupation contains two trades, data annotator and AI algorithm tester. Five grades; grade five (entry) carries 60 reference teaching hours. The weighting tables are checkable: at grade five, data labelling is 50% of the theoretical-knowledge weighting and 60% of the skill weighting (grade four: 40% and 50%).

**How to cite it.** Useful for hiring, pricing and training design; cite to the table and the percentage:

> Training follows the grade-five requirements of the *National Vocational Skill Standard for Artificial Intelligence Trainers* (2021 edition, occupation code 4-04-05-05), where data labelling carries 50% of the theory weighting and 60% of the skill weighting (weighting tables 4.1 and 4.2).

**What it does not cover.** It says nothing about how many items a batch needs, what agreement is acceptable, or how to write a criterion. It certifies a person's operations and knowledge, not the quality of a dataset: an annotator trained exactly to this standard can still produce a meaningless 0.87 against a codebook with no criteria.

## EU AI Act, Articles 10 and 53

Regulation (EU) 2024/1689. The two articles govern different things and should not be cited in one breath. This section cites the original text in OJ L, 12.7.2024; the 2026 consolidated version deletes paragraph 10(5), which is where the sentence about special categories appears, and citations to Article 10(2) are unaffected.

**Article 10 (data and data governance)** applies to high-risk AI systems: training, validation and testing data sets must be relevant, sufficiently representative and, to the best extent possible, free of errors and complete in view of the intended purpose, with appropriate statistical properties where relevant, and with an examination of possible biases that could affect health, safety or fundamental rights or lead to prohibited discrimination, plus measures to detect and mitigate them. Special categories of personal data may be processed for bias detection, subject to safeguards. **Article 53** applies to providers of general-purpose models: technical documentation, information for downstream providers, a copyright policy, and a publicly available summary of training content detailed enough to be useful. Article 53(1)(d) says *content used for training*, not training data, and the AI Office template published 2025-07-24 follows that wording — a list of the main data collections plus a narrative, not an itemised corpus. Models released under a free and open licence are exempted by Article 53(2) from the documentation and downstream-information duties; the summary and the copyright policy remain.

**How to cite it.** Cite the article, and state the addressee and the date:

> Training-data governance follows AI Act Article 10(2) for the high-risk system; the general-purpose model's disclosure duty is Article 53(1)(d). Article 53 applies from 2025-08-02; Article 10 applies to the Annex III high-risk systems from 2026-08-02 (Article 113).

**What it does not cover.** Low-risk systems, for which Article 10 does not apply; sample sizes; coefficient thresholds. "Sufficiently representative" is left undefined and unmeasurable as written — turning it into a checkable condition (stratify by language or region, a minimum per stratum, a stated bias examination) is your job. Chapter 9 shows how; the article does not.

## A citation block you can paste into a delivery note

| Slot | What goes in it |
|---|---|
| Process | Labelling organised according to GB/T 42755-2023 |
| Management | Data quality record kept following ISO/IEC 5259-3:2024 |
| Governance | Training-data governance following AI Act Article 10(2) |
| People | Annotators and reviewers staffed to grade-five requirements of the 2021 vocational standard |
| This batch's figures | κ 0.842 (n=54, 6 blanks excluded, two raters a×b), per class 0.730–0.936 |
| This project's threshold | κ ≥ 0.667, on the grounds that Krippendorff's convention treats anything below it as unusable and anything below 0.800 as exploratory only (Ch. 11) |

The last two rows are the only checkable rows in that table, and the only two that survive a dispute. The first four say you followed a process. The last two say how far the process got.

## What this appendix does not prove

A standard guarantees neither compliance nor quality. An acceptance clause citing all four texts correctly can still wave through 60 items, κ 0.842, and 11.7% of demand left unmodelled — by their own scope clauses, none of the four contains a sentence that tells you whether that 11.7% is deliverable.
