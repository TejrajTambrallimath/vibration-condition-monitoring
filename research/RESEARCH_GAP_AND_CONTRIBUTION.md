# Research Gap and Project Contribution

## 1. Purpose and evidence boundary

This document synthesizes the approved project facts and the three research papers currently analysed in this repository. It defines a **project-specific, defensible gap and contribution**; it does not claim that no prior work exists on vibration-based imbalance detection.

Evidence base:
- [Primary base paper — Mian et al. (2023)](BASE_PAPER.md)
- [IEEE comparison 01 — Ali et al. (2024)](IEEE_COMPARISON_01.md)
- [IEEE comparison 02 — Lee and Kim (2025)](IEEE_COMPARISON_02.md)
- [Project technical facts](../PROJECT_FACTS.md)

Some detailed paper information is based on accessible abstracts or third-party full-text extraction and remains subject to verification against official PDFs. See each paper analysis for its evidence boundary.

## 2. What prior work establishes

### Mian et al. (2023) — AIoT anomaly detection

This Elsevier journal paper establishes a relevant edge-AIoT approach using MPU6050 vibration acquisition, Raspberry Pi 4B, statistical feature extraction, and machine-learning classification. It evaluates gear, bearing, and induction-motor testbeds and selects SVM for edge deployment.

**Relevance:** Supports the general vibration-sensing → feature extraction → ML classification → edge deployment architecture.

### Ali et al. (2024) — balanced/unbalanced rotating machinery

This IEEE conference paper is the closest experimental comparison identified so far. Its abstract describes a three-phase induction motor testbed, Raspberry Pi acquisition, an MPU6050 sensor, balanced/unbalanced conditions, nine temporal features, and SVM/Random Forest classification.

**Relevance:** Supports the use of supervised ML to distinguish balanced and unbalanced rotating-machine conditions with low-cost vibration sensing and Raspberry Pi acquisition.

### Lee and Kim (2025) — diverse operating conditions

This IEEE journal paper combines a self-supervised speed-classification task with six statistical vibration features and evaluates across multiple datasets and operating conditions, including a run-to-failure scenario.

**Relevance:** Highlights operating-speed variation as an important challenge for reliable vibration-based anomaly detection. It also shows why validation at one operating condition should not be presented as proof of multi-speed robustness.

## 3. Project-specific research gap

The reviewed works demonstrate that vibration-based machine anomaly detection, Raspberry Pi/edge processing, statistical feature extraction, and supervised classification are established approaches. Therefore, this project should **not** claim to introduce vibration-based fault diagnosis, MPU6050 sensing, Random Forest classification, or edge ML as new concepts.

The narrower project opportunity is to implement and document a compact, low-cost, embedded-oriented experimental prototype that:

1. acquires three-axis vibration from a small rotating DC-motor and disc setup using a GY-521 board marked MPU-6050 and Raspberry Pi 4;
2. creates two explicitly controlled experimental conditions — balanced disc and magnet-induced imbalance;
3. converts timestamped raw readings into six transparent time-domain features (RMS and peak-to-peak for X, Y, and Z);
4. compares three conventional classifiers (Decision Tree, Random Forest, and RBF-SVM) using recording-wise Leave-One-Group-Out validation, rather than randomly splitting adjacent windows from the same recording across training and test sets; and
5. demonstrates local inference on the Raspberry Pi with NORMAL/ABNORMAL status displayed on a terminal and 16×2 LCD.

This is a **practical implementation and controlled-evaluation gap**, not a claim that the underlying algorithms or sensing architecture are novel.

## 4. Proposed research-gap statement

Although previous studies have demonstrated vibration-based anomaly detection in rotating machinery using MEMS accelerometers, statistical features, machine-learning classifiers, and edge-computing platforms, there remains practical value in developing and documenting compact embedded prototypes that can be reproduced with accessible hardware and transparent signal-processing steps. In particular, a controlled balanced-versus-imbalanced rotating-disc experiment can be used to demonstrate three-axis vibration acquisition, simple time-domain feature extraction, comparison of conventional classifiers, and local inference on a Raspberry Pi. The present work addresses this implementation-oriented objective and evaluates the two controlled conditions using recording-wise validation.

This wording is intentionally limited to the reviewed literature and the actual implementation. Do not convert it into a broad claim that existing systems lack embedded implementation or that no comparable system has been published.

## 5. Project objectives aligned with the gap

1. Develop a Raspberry Pi-based vibration acquisition setup using the GY-521/MPU-6050-marked sensor board.
2. Record three-axis vibration data under balanced and magnet-induced imbalanced rotating-disc conditions.
3. Segment the recordings into non-overlapping 100-sample windows and extract six statistical time-domain features.
4. Compare Decision Tree, Random Forest, and RBF-SVM using recording-wise Leave-One-Group-Out validation.
5. Deploy the selected Random Forest model for local inference and display the predicted condition on the terminal and LCD.

These objectives describe the implemented project. They do not imply remaining-useful-life estimation or prediction of when a machine will fail.

## 6. Defensible project contributions

The contributions should be presented as follows:

### Contribution 1 — Embedded experimental implementation

A Raspberry Pi 4-based prototype integrates three-axis vibration acquisition, motor testbed operation, local data handling, and condition display.

### Contribution 2 — Controlled imbalance dataset

A small experimental dataset was collected from balanced and magnet-induced imbalanced rotating-disc conditions. It contains six recordings (three per class), each approximately 60 seconds and 6,000 samples, collected at a 30% PWM setting.

### Contribution 3 — Transparent time-domain feature pipeline

A reproducible feature pipeline extracts six features from non-overlapping 100-sample windows: X/Y/Z RMS and peak-to-peak values.

### Contribution 4 — Recording-wise model comparison

Decision Tree, Random Forest, and RBF-SVM were compared using Leave-One-Group-Out validation with recording filename as the group. All three models reported 100% accuracy and the same reported ABNORMAL precision, recall, and F1-score on this dataset. Random Forest was selected for live inference, not because it achieved higher validation accuracy.

### Contribution 5 — Local inference demonstration

The saved Random Forest model was used for live local classification on the Raspberry Pi, with NORMAL/ABNORMAL status shown on the terminal and 16×2 LCD. The reported ten consecutive predictions per class are a short demonstration, not a reliability benchmark.

## 7. Results claim that is safe to make

On the six controlled recordings collected at 30% PWM, all three evaluated classifiers achieved 100% accuracy under the project's Leave-One-Group-Out evaluation, in which each complete recording was held out in turn. This result indicates that the selected features separated the two recorded experimental conditions in this dataset.

It does **not** establish:
- generalisation to other motors or machine types;
- robustness across measured RPM values or operating speeds;
- diagnosis of bearing, gear, electrical, or other fault types;
- industrial reliability or calibrated vibration severity;
- prediction of failure time or remaining useful life.

Only three independent recordings per class were available. The result should therefore be reported as preliminary controlled-experiment performance.

## 8. Limitations that shape future work

1. **Limited independent recordings:** collect more independent recordings across different sessions and setups.
2. **Single final PWM setting:** conduct a systematic multi-speed experiment and measure actual RPM with a suitable speed sensor; PWM duty is not RPM.
3. **Two-condition scope:** add other controlled fault conditions only when the hardware and experimental procedure can produce them safely and repeatably.
4. **No reference calibration:** compare sensor readings with a calibrated vibration instrument if quantitative vibration severity is required.
5. **No resource benchmarks:** measure inference latency, memory usage, and long-duration stability before making edge-performance claims.
6. **No RUL modelling:** remaining useful life or time-to-failure estimation would require appropriate run-to-failure data and a separate methodology.

## 9. Recommended wording for the paper

**Research gap:** Use the statement in Section 4.

**Main contribution:** “This work presents a compact Raspberry Pi-based vibration condition-monitoring prototype for controlled balanced and magnet-induced imbalanced rotating-disc conditions. The system extracts six time-domain features from three-axis accelerometer data, compares three conventional machine-learning classifiers using recording-wise validation, and demonstrates local condition classification through a terminal and LCD interface.”

**Performance statement:** “All three classifiers achieved 100% accuracy on the six-recording controlled dataset under Leave-One-Group-Out evaluation. The result is preliminary and limited to the tested setup and operating condition.”

Avoid terms such as “novel algorithm,” “predicts vehicle failure,” “industrial-grade,” or “general fault diagnosis.”

## 10. References

1. T. Mian, A. Choudhary, S. Fatima, and B. K. Panigrahi, “Artificial intelligence of things based approach for anomaly detection in rotating machines,” *Computers & Electrical Engineering*, vol. 109, Part A, Art. no. 108760, 2023, doi: [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760).
2. S. Z. Ali, S. H. Ali, A. Javeed, I. Ullah, S. A. Memon, and S. Manzoor, “Supervised Learning Approaches for Vibration Analysis and Anomaly Detection in Rotating Machines,” in *2024 3rd International Conference on Emerging Trends in Electrical, Control, and Telecommunication Engineering (ETECTE)*, 2024, doi: [10.1109/ETECTE63967.2024.10824020](https://doi.org/10.1109/ETECTE63967.2024.10824020).
3. S. Lee and T. Kim, “Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics,” *IEEE Transactions on Instrumentation and Measurement*, vol. 74, Art. no. 3540215, 2025, doi: [10.1109/TIM.2025.3573336](https://doi.org/10.1109/TIM.2025.3573336).
