# Literature Review and Comparative Analysis

**Purpose:** Consolidate the papers currently available and verified for this project. This is a research comparison, not a claim that every paper's full text has been analysed. The original locked 18-paper IEEE list is preserved as a separate selection; its complete bibliographic metadata and exact numbering need to be reconciled before it is presented as a final numbered bibliography.

## 1. Main comparative papers

| Paper | Publication type | Problem / testbed | Sensor / platform | Features / method | Main result or contribution | Relevance to this project |
|---|---|---|---|---|---|---|
| T. Mian, A. Choudhary, S. Fatima, and B. K. Panigrahi, “Artificial Intelligence of Things Based Approach for Anomaly Detection in Rotating Machines,” *Computers & Electrical Engineering*, vol. 109, Art. 108760, 2023. DOI: 10.1016/j.compeleceng.2023.108760. | Elsevier journal; **not IEEE** | Gear test rig, bearing test rig and induction motor; multiple fault classes and speed conditions | MPU6050 accelerometer and Raspberry Pi 4B edge device | Nine statistical features; Naive Bayes, weighted k-NN, RNN and SVM; SVM selected for edge deployment | Reports binary gear classification at 100%; multi-class bearing accuracy 91.02–99.33%; induction-motor accuracy 93.64–99.92%; includes web-based remote monitoring/control | **Primary base paper.** Closest architecture match (MPU6050 + Raspberry Pi + vibration + edge ML). Broader testbeds and richer feature set than our two-condition disc-imbalance prototype. |
| S. Z. Ali, S. H. Ali, A. Javeed, I. Ullah, S. A. Memon, and S. Manzoor, “Supervised Learning Approaches for Vibration Analysis and Anomaly Detection in Rotating Machines,” 2024 3rd International Conference on Emerging Trends in Electrical, Control, and Telecommunication Engineering (ETECTE). DOI: 10.1109/ETECTE63967.2024.10824020. | IEEE conference paper | Three-phase induction motor testbed; balanced/healthy and externally introduced imbalance, looseness and shaft-deflection conditions; tests at multiple motor speeds | Raspberry Pi 3B and tri-axis MPU-6050 mounted radially on the motor; sampling frequency 300 Hz | Nine time-domain features (energy, minimum, mean, maximum, standard deviation, RMS, skewness, peak-to-peak and kurtosis); SVM and Random Forest, with grid-search hyperparameter tuning | The paper reports maximum accuracy of approximately 98% for SVM and 100% for Random Forest. The dataset table reports 300 Hz acquisition at four stated speeds (1140, 1380, 1920 and 2340 RPM); these speeds and results belong to the paper's testbed, not our project. | **Very close physical-method comparison.** It uses the same MPU-6050 family and Raspberry Pi edge acquisition, and directly includes imbalance. However, it uses a Raspberry Pi 3B, a three-phase induction motor, radial sensor mounting, 300 Hz sampling and a broader fault set; our project uses a DC motor, Raspberry Pi 4, nominal/median 100 Hz and one imbalance condition. Conference paper, not journal. |
| S. Lee and T. Kim, “Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics,” *IEEE Transactions on Instrumentation and Measurement*, vol. 74, Art. 3540215, 2025. DOI: 10.1109/TIM.2025.3573336. | IEEE journal | Anomaly detection across diverse operating conditions and multiple vibration datasets | Vibration accelerometer data plus Hall-sensor speed information in the described method | Self-supervised auxiliary speed-classification task, six vibration statistics (mean, peak, RMS, crest factor, skewness, kurtosis), Local Outlier Factor anomaly detection | Uses speed-related representation to address condition variation; paper compares across three datasets and diverse conditions | **Important methodological contrast.** Our final dataset uses one PWM setting and does not measure RPM; this paper supports discussing operating-speed variation as a limitation/future-work requirement, not as a method we implemented. |

## 2. Additional closely related IEEE references

| Paper | Verified metadata | What it contributes | Relevance / caution |
|---|---|---|---|
| D. Hu, C. Zhang, T. Yang, and G. Chen, “An Intelligent Anomaly Detection Method for Rotating Machinery Based on Vibration Vectors,” *IEEE Sensors Journal*, vol. 22, no. 14, pp. 14294–14305, 2022. DOI: 10.1109/JSEN.2022.3179740. | IEEE journal; title, authors, venue and DOI verified | Uses FFT-based order analysis to derive vibration vectors (amplitude and phase); learns a normal acceptance region using support vector data description; evaluates steam turbine and steam feed pump datasets under constant and variable speed | Useful for anomaly-detection theory and speed-aware vibration analysis. Not the same sensor, feature pipeline or binary disc-imbalance task. |
| L. A. dos Santos Pedotti, R. M. Zago, M. Giesbrecht, and F. Fruett, “Low-Cost MEMS Accelerometer Network for Rotating Machine Vibration Diagnostics,” *IEEE Instrumentation & Measurement Magazine*, vol. 23, no. 7, pp. 25–33, 2020. DOI: 10.1109/MIM.2020.9234762. | IEEE magazine article; bibliographic metadata verified | Low-cost MEMS accelerometer network for rotating-machine diagnostics; targets unbalance, load and rotor obstruction | Strong support for low-cost MEMS vibration sensing and imbalance relevance. It is a sensor-network/magazine architecture, not our Raspberry Pi + single module implementation. |
| L. A. dos Santos Pedotti, R. M. Zago, and F. Fruett, “Application of Low-Cost MEMS Accelerometer to Measure Unbalancing and Load on a BLDC Motor,” 2017 2nd International Symposium on Instrumentation Systems, Circuits and Transducers (INSCIT). DOI: 10.1109/INSCIT.2017.8103512. | IEEE conference paper; bibliographic metadata verified | Uses low-cost MEMS accelerometer to measure imbalance and load on a BLDC motor | Very relevant to physical imbalance measurement. Do not assume its motor, mounting, sensor axes or signal processing match our testbed without checking the full paper. |

## 3. Literature synthesis

The selected literature supports four main themes:

1. **Low-cost vibration sensing and physical imbalance:** Pedotti et al. demonstrate MEMS accelerometer use for imbalance/load on a BLDC motor; the 2020 sensor-network article extends this to rotating-machine diagnostics. These support the physical sensing rationale.
2. **Edge-based vibration classification:** Mian et al. provide the closest overall architecture precedent using an MPU6050, Raspberry Pi 4B, statistical features and an edge-deployed classifier. This is the primary base paper, but it is an Elsevier journal article rather than an IEEE paper.
3. **Feature-based anomaly detection:** Hu et al. show an alternative vibration-vector/order-analysis method. Mian et al. use a broader nine-feature statistical representation. Our implemented model uses six simple time-domain features only.
4. **Operating-condition robustness:** Lee and Kim explicitly account for rotating-speed variation. Our final data are from one PWM duty setting and no RPM measurement; this is a material limitation and a clear future experimental direction.

## 4. Comparison against the implemented project

| Dimension | Literature examples | Current project |
|---|---|---|
| Machine/testbed | Turbine, pump, gear/bearing rigs, induction motor, BLDC motor and rotating-machine datasets | SSF RS-775-12V DC motor with rotating disc |
| Condition | Multiple machine faults, anomaly regions, imbalance/load | Balanced vs magnet-induced imbalance only |
| Sensor | MEMS accelerometers; MPU6050 in Mian et al. | GY-521 board marked MPU-6050; silicon identity not independently confirmed |
| Edge platform | Raspberry Pi 4B in Mian et al.; other embedded/edge systems in literature | Raspberry Pi 4 |
| Features | Time-domain statistics, FFT/order features, learned representations, vibration vectors | Six time-domain features: X/Y/Z RMS and peak-to-peak |
| Classifiers | SVM/SVDD, k-NN, NB, RNN, deep CNN/GCN and anomaly detectors | Decision Tree, Random Forest, RBF-SVM |
| Validation | Varies by paper; some use multiple machines/speeds/datasets | Leave-One-Group-Out by recording, six recordings, one 30% PWM setting |
| Output | Web/remote monitoring, edge alerts, diagnostic classes | Local terminal and 16×2 LCD |
| Claimed scope | Depends on each paper; some address broader faults and operating conditions | Controlled binary condition classification, not RUL or comprehensive fault diagnosis |

## 5. Defensible research gap

Prior work already demonstrates MEMS vibration sensing, imbalance diagnosis, Raspberry Pi edge computing and machine-learning-based rotating-machinery anomaly detection. Therefore, this project must not claim that these components or their combination are unprecedented.

The defensible contribution is a focused, reproducible educational implementation of a controlled balanced-versus-magnet-induced-imbalanced rotating-disc experiment, using three-axis acquisition, six interpretable time-domain features, recording-wise validation of three conventional classifiers and local Raspberry Pi inference with LCD output.

## 6. Status of the previously locked 18-paper list

The project history contains a user-approved locked 18-paper IEEE selection. The recovered conversation summaries contain inconsistent numbering for some titles and incomplete metadata for several entries. To honour the instruction not to replace or silently reorder that list, this document does **not** fabricate a complete 18-row bibliography from partial memory. The six references above are the papers for which enough bibliographic and topical information is currently available to make a defensible comparison. Before a final paper submission, reconcile the original 18 references against the user's saved IEEE Xplore PDFs/DOIs and complete a row for each one.

## 7. References and verification links

1. Mian et al. (Elsevier): https://doi.org/10.1016/j.compeleceng.2023.108760
2. Ali et al. (IEEE ETECTE 2024): https://doi.org/10.1109/ETECTE63967.2024.10824020
3. Lee and Kim (IEEE TIM 2025): https://doi.org/10.1109/TIM.2025.3573336
4. Hu et al. (IEEE Sensors Journal 2022): https://doi.org/10.1109/JSEN.2022.3179740
5. Pedotti et al. (IEEE Instrumentation & Measurement Magazine 2020): https://doi.org/10.1109/MIM.2020.9234762
6. Pedotti et al. (IEEE INSCIT 2017): https://doi.org/10.1109/INSCIT.2017.8103512
