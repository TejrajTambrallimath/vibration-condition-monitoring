# Research Library

## Purpose

This folder organises the research literature and analysis supporting the project:

**Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning**

The research library supports technical understanding, literature review, research-gap analysis and comparison with the implemented prototype. It is not a substitute for the actual project evidence.

## Project-specific research scope

Prioritise publications related to:

1. Vibration-based condition monitoring and anomaly detection in rotating machinery.
2. Rotating-disc imbalance and other vibration-related machine conditions.
3. MEMS accelerometers and embedded vibration acquisition.
4. Statistical time-domain vibration features, especially RMS and peak-to-peak.
5. Classical machine-learning methods for vibration classification, including Decision Trees, Random Forest and SVM.
6. Recording-wise validation, data leakage, operating-condition dependence and edge inference.

Broader bearing-diagnosis and deep-learning papers may be useful background, but their methods must not be presented as methods implemented in this project.

## Planned research documents

| File | Purpose | Status |
|---|---|---|
| [BASE_PAPER.md](BASE_PAPER.md) | Analyse the selected primary base paper and explain its relationship to this project | To be completed after source verification |
| [IEEE_REFERENCES.md](IEEE_REFERENCES.md) | Maintain verified IEEE journal references and bibliographic details | To be completed after verification |
| [LITERATURE_REVIEW.md](LITERATURE_REVIEW.md) | Comparative review of six currently verified papers; original 18-paper list reconciliation remains pending | Draft added; bibliography reconciliation pending |
| [RESEARCH_GAP.md](RESEARCH_GAP.md) | Derive a defensible research gap and contribution from the literature and actual implementation | To be completed |

## Reference verification rules

For every publication, verify against the publisher page, DOI record or the paper itself:

- Exact title and complete author list.
- Journal or conference name and publication type.
- Publication year and available volume, issue, pages or article number.
- DOI and official publisher landing page.
- Actual problem, sensor/data source, features, algorithms, validation method and reported results.
- Relevance to the project's controlled rotating-disc imbalance experiment.

Do not infer paper contents from a title, search snippet or citation copied from another list. If full text is unavailable, clearly mark which details could not be checked.

## How to compare papers with this project

Use a consistent comparison structure:

| Dimension | Questions to answer |
|---|---|
| Problem and machine | What machine and condition are studied? |
| Sensor and acquisition | What sensor, mounting, sampling and acquisition platform are used? |
| Dataset | What data source, number of independent runs and operating conditions are used? |
| Features | Time-domain, frequency-domain, time-frequency or learned features? |
| Model | Which classifier or detection method is used? |
| Validation | Are recordings/runs kept separate between training and testing? |
| Results | Which metrics are reported, and under what test conditions? |
| Limitations | What generalisation, calibration or deployment limitations are acknowledged? |
| Relevance | What is directly comparable, partially relevant or different from our implementation? |

## Academic integrity and scope

- Cite the original publication, not this repository, for claims about prior research.
- Do not copy paper text, figures or tables without permission and proper attribution.
- Do not claim that a method from a reference was implemented unless the project source code and experiment confirm it.
- Distinguish the primary base paper, supporting journal literature and conference papers.
- Do not claim novelty merely because a combination of components differs.
- The project currently demonstrates two controlled conditions: balanced and magnet-induced imbalanced rotating-disc arrangements.
- The project does not implement remaining-useful-life prediction, future failure-time prediction or comprehensive vehicle/machinery fault diagnosis.

## Relationship to project evidence

Use these repository documents alongside the research library:

- [Project Master Record](../PROJECT_MASTER_RECORD.md) — authoritative implementation facts.
- [Project Facts](../PROJECT_FACTS.md) — concise technical reference.
- [Evidence Index](../EVIDENCE_INDEX.md) — maps claims to supporting project evidence.
- [Repository Status](../REPOSITORY_STATUS.md) — distinguishes final implementation from earlier development files.

A literature-derived research gap must be consistent with both verified publications and the actual implemented project.