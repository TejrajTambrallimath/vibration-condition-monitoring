# IEEE Comparison Paper 01 — Balanced/Unbalanced Rotating-Machine Vibration Classification

## 1. Bibliographic details

- **Title:** Supervised Learning Approaches for Vibration Analysis and Anomaly Detection in Rotating Machines
- **Authors:** Syed Zulfiqar Ali, Syed Hasnat Ali, Anees Javeed, Ihsan Ullah, Sufyan Ali Memon, and Sajjad Manzoor
- **Publication:** 2024 3rd International Conference on Emerging Trends in Electrical, Control, and Telecommunication Engineering (ETECTE 2024), Proceedings
- **Publisher:** IEEE
- **Publication type:** Peer-reviewed conference contribution (not a journal article)
- **Year:** 2024
- **DOI:** [10.1109/ETECTE63967.2024.10824020](https://doi.org/10.1109/ETECTE63967.2024.10824020)
- **IEEE Xplore search:** [Search the DOI on IEEE Xplore](https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=10.1109%2FETECTE63967.2024.10824020)
- **Metadata/abstract record:** [Sejong University research portal](https://sejong.elsevierpure.com/en/publications/supervised-learning-approaches-for-vibration-analysis-and-anomaly/)

Bibliographic details and the abstract were checked against the university research portal record, which identifies the IEEE proceedings publication and DOI.

## 2. Why this paper is highly relevant

This is a particularly close experimental comparison for our work because the abstract describes:
- a rotating-machine testbed with balanced (healthy) and unbalanced (faulty) conditions;
- a three-phase induction motor;
- Raspberry Pi for signal acquisition;
- an MPU6050 vibration sensor;
- a coupling arrangement that allows motor balance to be adjusted; and
- supervised ML classification using SVM and Random Forest.

Our prototype also compares a balanced rotating-disc condition with a deliberately introduced imbalance, uses Raspberry Pi and a GY-521 board marked MPU-6050, and evaluates conventional ML classifiers.

## 3. Methodology reported in the abstract

The authors designed a testbed to generate vibration datasets for balanced and unbalanced motor conditions. The abstract describes a three-phase induction motor, Raspberry Pi signal acquisition, an MPU6050 vibration sensor, and an adjustable coupling system to vary motor balance.

They apply:
1. Support Vector Machine (SVM)
2. Random Forest (RF)

A grid-search algorithm is used for hyperparameter tuning of both models. The abstract reports nine optimally selected temporal features and maximum accuracies of approximately 98% for SVM and 100% for RF.

**Scope of available evidence:** These details are confirmed by the accessible abstract record. The full paper has not yet been inspected here. Do not infer the exact nine feature names, sampling rate, window length, data volume, split strategy, sensor orientation, or per-class metrics from the abstract.

## 4. Comparison with our implemented prototype

| Aspect | Ali et al. (2024) | Our implemented prototype |
|---|---|---|
| Publication | IEEE conference paper | Student experimental project |
| Machine | Three-phase induction motor | 12 V DC motor with rotating disc |
| Conditions | Balanced and unbalanced motor | Balanced disc and magnet-induced disc imbalance |
| Sensor | MPU6050 | GY-521 breakout board marked MPU-6050 |
| Acquisition/edge device | Raspberry Pi | Raspberry Pi 4 |
| Models | SVM and Random Forest | Decision Tree, Random Forest, RBF-SVM |
| Hyperparameter selection | Grid search reported | Fixed documented settings in the final comparison scripts |
| Features | Nine optimally selected temporal features | Six time-domain features: X/Y/Z RMS and peak-to-peak |
| Reported performance | Approximately 98% SVM and 100% RF (abstract-level report) | All three models reported 100% in leave-one-recording-out evaluation |
| Data validation | Exact split protocol not visible in the abstract | Leave-One-Group-Out, holding out one complete recording per fold |
| Output/deployment | Real-time anomaly detection is stated; exact interface needs full-text verification | Local Raspberry Pi inference, terminal and 16×2 LCD status |

## 5. Research relevance and interpretation

This paper provides direct prior-art evidence that supervised SVM and Random Forest models can be applied to vibration data from balanced and unbalanced rotating-machine conditions using a Raspberry Pi and MPU6050-based acquisition arrangement.

It is particularly useful for:
- motivating the balanced-versus-unbalanced experimental design;
- justifying comparison of SVM and Random Forest;
- discussing statistical/temporal vibration features; and
- comparing a Raspberry Pi-based acquisition architecture.

The reported 100% Random Forest result in the paper must not be treated as directly equivalent to our 100% result. The motor, testbed, feature set, dataset, and validation protocol differ. Our reported 100% is based on only six independent recordings (three per class) and leave-one-recording-out evaluation. The number alone does not demonstrate generalisation to new motors or operating speeds.

## 6. How it differs from our primary base paper

| Aspect | Mian et al. (2023), Elsevier journal | Ali et al. (2024), IEEE conference |
|---|---|---|
| Core scope | AIoT anomaly detection across gear, bearing, and induction-motor testbeds | Supervised vibration classification of balanced/unbalanced motor conditions |
| Sensor and platform | MPU6050 + Raspberry Pi 4B | MPU6050 + Raspberry Pi |
| Models | Four classifiers; SVM selected for edge deployment | SVM and Random Forest |
| Features | Nine statistical features described in the full-text extraction | Nine optimally selected temporal features (names require full paper) |
| Closest relevance | Edge AIoT architecture and remote monitoring | Experimental balanced/unbalanced setup similar to our rig |

Use Mian et al. (2023) as the broader edge-AIoT methodological base paper and Ali et al. (2024) as the closest experimental comparison identified so far.

## 7. Details to verify from the complete IEEE paper

Before using detailed methodology or numerical comparisons in the final research paper, inspect the IEEE PDF and confirm:
- exact motor and coupling/testbed arrangement;
- exact sensor mounting location, axis, and orientation;
- sampling frequency and acquisition duration;
- segmentation/windowing procedure and number of samples;
- the names, equations, and selection method for the nine temporal features;
- dataset size and class balance;
- train/validation/test split and whether recordings or windows are separated between sets;
- grid-search parameter ranges and final SVM/RF parameters;
- confusion matrices and class-wise precision, recall, and F1;
- whether real-time inference was deployed on Raspberry Pi and measured resource/latency values.

## 8. Reference

S. Z. Ali, S. H. Ali, A. Javeed, I. Ullah, S. A. Memon, and S. Manzoor, “Supervised Learning Approaches for Vibration Analysis and Anomaly Detection in Rotating Machines,” in *2024 3rd International Conference on Emerging Trends in Electrical, Control, and Telecommunication Engineering (ETECTE)*, 2024, doi: [10.1109/ETECTE63967.2024.10824020](https://doi.org/10.1109/ETECTE63967.2024.10824020).

### Sources checked

- Sejong University research portal record and abstract: https://sejong.elsevierpure.com/en/publications/supervised-learning-approaches-for-vibration-analysis-and-anomaly/
- DOI: https://doi.org/10.1109/ETECTE63967.2024.10824020
- IEEE Xplore DOI search: https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=10.1109%2FETECTE63967.2024.10824020
