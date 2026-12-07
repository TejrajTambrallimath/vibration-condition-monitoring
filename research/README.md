# Research Library

## Purpose

This folder organises the research literature and analysis supporting the project:

**Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning**

The research library supports technical understanding, literature review, research-gap analysis and comparison with the implemented prototype. It is not a substitute for the actual project evidence.

## Key research documents

| File | Purpose | Status |
|---|---|---|
| [SELECTED_18_PAPERS_REGISTER.md](SELECTED_18_PAPERS_REGISTER.md) | Recovered locked 18-paper selection, DOI/source links where verified, relevance and citation cautions | Added; some metadata still needs verification |
| [BASE_PAPER.md](BASE_PAPER.md) | Analysis of the primary base paper | Available |
| [IEEE_COMPARISON_01.md](IEEE_COMPARISON_01.md) | Analysis of the 2024 IEEE ETECTE conference paper | Available |
| [IEEE_COMPARISON_02.md](IEEE_COMPARISON_02.md) | Analysis of the 2025 IEEE TIM journal paper | Available |
| [LITERATURE_REVIEW.md](LITERATURE_REVIEW.md) | Comparative review of six papers with sufficient verified information | Draft available |
| [RESEARCH_GAP_AND_CONTRIBUTION.md](RESEARCH_GAP_AND_CONTRIBUTION.md) | Defensible research gap and project contribution | Available |

## Project-specific research scope

Prioritise publications related to vibration-based condition monitoring, rotating-disc imbalance, MEMS accelerometers, time-domain vibration features, classical machine learning, recording-wise validation, data leakage, operating-condition dependence and edge inference.

Broader bearing-diagnosis and deep-learning papers may be useful background, but their methods must not be presented as methods implemented in this project.

## Reference verification rules

For every publication, verify the exact title, complete authors, journal/conference, year, volume/issue/pages or article number, DOI and claims against the publisher page or original paper. Do not invent missing metadata. The recovered 18-paper register clearly marks entries where title/DOI pairing or bibliographic details still require confirmation.

## Full-text PDF policy

The selected-18 register contains citation metadata and publisher links, not publisher full-text PDFs. The original PDFs were not present in the repository research folder when the register was created. Download papers through the institution's IEEE subscription for reading. Do not commit copyrighted full-text PDFs to a public repository unless redistribution is permitted.

## Academic integrity and project scope

- Cite original publications for claims about prior research.
- Do not copy paper text, figures or tables without permission and proper attribution.
- Do not claim a literature method was implemented unless source code and experiment confirm it.
- Distinguish the Elsevier primary base paper from IEEE journal and conference comparisons.
- The final project demonstrates balanced versus magnet-induced imbalanced rotating-disc conditions only.
- The final implementation uses six time-domain features (X/Y/Z RMS and peak-to-peak), Decision Tree / Random Forest / SVM comparison, and local Random Forest inference on Raspberry Pi 4.
- Do not claim FFT, EEMD, CNN, GCN, entropy features, envelope analysis, self-supervised learning, RUL or comprehensive machinery diagnosis as implemented.

## Relationship to project evidence

- [Project Master Record](../PROJECT_MASTER_RECORD.md) — authoritative implementation facts.
- [Project Facts](../PROJECT_FACTS.md) — concise technical reference.
- [Evidence Index](../EVIDENCE_INDEX.md) — maps claims to project evidence.
- [Repository Status](../REPOSITORY_STATUS.md) — distinguishes final implementation from earlier development files.
