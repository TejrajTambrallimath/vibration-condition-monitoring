# IEEE Comparison Paper 02 — Diverse Operating Conditions and Vibration Statistics

## 1. Bibliographic details

- **Title:** Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics
- **Authors:** Seongjae Lee and Taehyoun Kim
- **Journal:** *IEEE Transactions on Instrumentation and Measurement*
- **Volume:** 74
- **Article number:** 3540215
- **Publication date:** 26 May 2025
- **DOI:** [10.1109/TIM.2025.3573336](https://doi.org/10.1109/TIM.2025.3573336)
- **IEEE Xplore:** [Document 11015339](https://ieeexplore.ieee.org/document/11015339/)
- **Publication type:** IEEE journal article.

Bibliographic information and the abstract were checked against IEEE Xplore and the University of Seoul research record.

## 2. Why this paper is relevant

This paper is relevant to our project because it studies vibration-based anomaly detection in rotating machinery, combines vibration statistics with machine-learning features, considers multiple operating conditions, and reports real-time inference on an edge platform.

Its strongest relevance is not the exact hardware setup, but its treatment of statistical vibration features and operating-condition variability. It helps us explain why performance observed at one motor speed should not automatically be assumed to hold at other speeds.

## 3. Methodology reported in the abstract

The authors address two challenges:
- limited availability of labelled faulty-machine data; and
- changes in machine operating conditions, particularly rotating speed.

Their approach has two main stages:

1. **Self-supervised pretext task:** Train an auxiliary classifier to classify rotating speed. The learned outputs are intended to encode fault-discriminative information associated with operating speed. The abstract notes that speed can be obtained using a Hall sensor.
2. **Hybrid feature construction:** Combine the auxiliary classifier outputs with six statistical features extracted from raw vibration signals. The statistical features add information about signal magnitude and asymmetry that the auxiliary classifier outputs alone may not capture.

The authors evaluate the approach on three vibration datasets covering multiple operating conditions, including a real-world run-to-failure scenario. They report that the proposed method outperforms 11 state-of-the-art anomaly-detection methods and supports real-time inference on an edge device.

**Evidence boundary:** These are abstract-level details. The exact six statistical feature names, auxiliary model architecture, datasets, split protocol, edge hardware, latency, and numerical performance values have not been verified from the full paper and are not invented here.

## 4. Comparison with our implemented prototype

| Aspect | Lee and Kim (2025) | Our implemented prototype |
|---|---|---|
| Main focus | Anomaly detection across diverse operating conditions | Binary classification of two controlled rotating-disc conditions |
| Learning approach | Self-supervised speed-classification pretext task + vibration statistics | Supervised Decision Tree, Random Forest, and RBF-SVM |
| Vibration features | Six statistical features combined with auxiliary classifier outputs | Six time-domain features: X/Y/Z RMS and peak-to-peak |
| Operating conditions | Multiple conditions across three datasets | Final recorded dataset at 30% PWM only |
| Speed measurement | Abstract describes use of a Hall sensor to obtain speed | Actual RPM not measured; PWM duty is not RPM |
| Validation scope | Three datasets, multiple conditions, and a run-to-failure scenario | Six recordings, three per class, leave-one-recording-out validation |
| Edge inference | Real-time edge inference reported | Local inference on Raspberry Pi 4 |
| Fault/health task | Machine anomaly detection | Balanced disc versus magnet-induced imbalance |

## 5. What this paper contributes to our literature review

This paper is important for discussing the effect of operating conditions on vibration-based classification. Rotating speed changes the vibration signal, so a classifier trained at one speed may not generalise to other speeds.

It also provides a recent example of combining statistical vibration descriptors with learned features rather than relying on a single representation.

For our project, it supports a carefully worded limitation and future-work direction: the current final dataset was recorded at one PWM setting, and actual RPM was not measured. Systematic multi-speed data collection and speed-aware validation would be needed before making claims about robustness across operating speeds.

## 6. Differences and research positioning

Our prototype does not implement the paper's self-supervised speed pretext task, Hall-sensor-based speed measurement, multi-dataset training, or run-to-failure evaluation. We use six directly computed time-domain features and conventional supervised classifiers.

The paper should therefore be cited as a relevant advanced method for operating-condition robustness, not as a method replicated by our project.

## 7. Details to verify from the complete IEEE paper

Before writing a detailed technical comparison, inspect the IEEE PDF and confirm:
- exact six statistical feature definitions;
- architecture and training procedure of the speed pretext classifier;
- how the auxiliary outputs are combined with vibration statistics;
- names and characteristics of the three vibration datasets;
- the run-to-failure dataset and its evaluation protocol;
- the 11 comparison methods and evaluation metrics;
- exact numerical results;
- edge device hardware, inference latency, and computational requirements.

## 8. Reference

S. Lee and T. Kim, “Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics,” *IEEE Transactions on Instrumentation and Measurement*, vol. 74, Art. no. 3540215, 2025, doi: [10.1109/TIM.2025.3573336](https://doi.org/10.1109/TIM.2025.3573336).

### Sources checked

- IEEE Xplore publisher record: https://ieeexplore.ieee.org/document/11015339/
- University of Seoul research record and abstract: https://pure.uos.ac.kr/en/publications/hybrid-approach-for-machine-anomaly-detection-across-diverse-oper/
- DOI: https://doi.org/10.1109/TIM.2025.3573336
