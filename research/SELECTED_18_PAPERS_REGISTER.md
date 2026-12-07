# Selected 18 Research Papers — Reference Register

**Project:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning  
**Status:** Recovered locked selection; bibliographic reconciliation in progress  
**Purpose:** Preserve the previously selected 18-paper list without silently replacing or reordering it.

> **Important for the report deadline:** This is a reference register, not a repository of the publishers' full-text PDFs. The 18 original PDF files were not present in the current repository or current conversation uploads when this register was prepared. Do not represent publisher PDFs as uploaded. Use the DOI / IEEE Xplore links where verified, and cite only entries whose bibliographic details have been checked. Full-text publisher PDFs should be downloaded through the institution's IEEE subscription and stored only if the applicable licence permits repository redistribution. Do not commit copyrighted full text to a public GitHub repository without permission.

## Locked selection (original order)

| No. | Selected paper title | DOI / source status | Relevance to this project |
|---:|---|---|---|
| 1 | An Intelligent Anomaly Detection Method for Rotating Machinery Based on Vibration Vectors | Verified DOI: [10.1109/JSEN.2022.3179740](https://doi.org/10.1109/JSEN.2022.3179740) | Vibration-based anomaly detection; useful methodological comparison. |
| 2 | Application of Low-Cost MEMS Accelerometer to Measure Unbalancing and Load on a BLDC Motor | Verified DOI: [10.1109/INSCIT.2017.8103512](https://doi.org/10.1109/INSCIT.2017.8103512) | Directly relevant to MEMS vibration sensing and motor imbalance/load. |
| 3 | Low-Cost MEMS Accelerometer Network for Rotating Machine Vibration Diagnostics | Verified DOI: [10.1109/MIM.2020.9234762](https://doi.org/10.1109/MIM.2020.9234762) | Low-cost MEMS sensing for rotating-machine diagnostics. |
| 4 | Unbalance Fault Localization in Rotating Machinery Disks Using EEMD and Optimized Multi-Class SVM | DOI recovered: [10.1109/I2MTC.2017.7969886](https://doi.org/10.1109/I2MTC.2017.7969886); confirm title/metadata against IEEE Xplore before final citation. | Disc imbalance and vibration-signal classification. |
| 5 | Data-Augmentation Based CBAM-ResNet-GCN Method for Unbalance Fault Diagnosis of Rotating Machinery | DOI recovered: [10.1109/ACCESS.2024.3368755](https://doi.org/10.1109/ACCESS.2024.3368755); confirm title/metadata against IEEE Xplore before final citation. | Advanced learning approach for imbalance diagnosis; use as related work, not as the method implemented here. |
| 6 | Machine Learning Based Bearing Fault Diagnosis Using the Case Western Reserve University Data: A Review | Verified DOI: [10.1109/ACCESS.2021.3128669](https://doi.org/10.1109/ACCESS.2021.3128669) | Review of ML methods and CWRU bearing dataset. |
| 7 | Rolling Bearing Fault Diagnosis Based on Time-Frequency Feature Extraction and IBA-SVM | DOI / complete metadata not verified in the recovered record. | Time-frequency feature extraction and SVM comparison. |
| 8 | Bearing Fault Diagnosis With Envelope Analysis and Machine Learning Approaches Using CWRU Dataset | Verified DOI: [10.1109/ACCESS.2023.3283466](https://doi.org/10.1109/ACCESS.2023.3283466) | Envelope analysis and conventional ML for bearing vibration. |
| 9 | A New Bearing Fault Diagnosis Method Based on Fine-to-Coarse Multiscale Permutation Entropy, Laplacian Score and SVM | Verified DOI: [10.1109/ACCESS.2019.2893497](https://doi.org/10.1109/ACCESS.2019.2893497) | Entropy-based features, feature selection and SVM. |
| 10 | Improved Multivariate Hierarchical Multiscale Dispersion Entropy: A New Method for Industrial Rotating Machinery Fault Diagnosis | DOI / complete metadata not verified in the recovered record. | Advanced vibration feature extraction for rotating machinery. |
| 11 | Bearing Fault Detection Using Scalogram and Switchable Normalization-Based CNN | Verified DOI: [10.1109/ACCESS.2021.3089698](https://doi.org/10.1109/ACCESS.2021.3089698) | Time-frequency scalograms and CNN-based bearing diagnosis. |
| 12 | A Novel Method of Bearing Fault Diagnosis in Time-Frequency Graphs Using InceptionResNet and Deformable Convolution Networks | Verified DOI: [10.1109/ACCESS.2020.2995198](https://doi.org/10.1109/ACCESS.2020.2995198) | Deep learning on time-frequency representations. |
| 13 | An Explainable and Lightweight Improved 1-D CNN Model for Vibration Signals of Rotating Machinery | Verified DOI: [10.1109/JSEN.2023.3327783](https://doi.org/10.1109/JSEN.2023.3327783) | Lightweight and explainable vibration classification; useful embedded-computing context. |
| 14 | Deep Learning-Based Intelligent Fault Diagnosis Methods Toward Rotating Machinery | DOI / complete metadata not verified in the recovered record. | Broad review/context for deep-learning fault diagnosis. |
| 15 | Distribution Reshaping Transformation for Bearing Fault Diagnosis in Independent Cart Systems | DOI recovered in prior notes: [10.1109/ACCESS.2025.3636190](https://doi.org/10.1109/ACCESS.2025.3636190); title/DOI pairing requires confirmation. | Distribution transformation and bearing diagnosis; verify exact title and venue before citing. |
| 16 | Benchmarking Machine Learning Algorithms for Bearing Fault Classification Using Vibration Data: A Deployment-Oriented Study | Verified DOI: [10.1109/ACCESS.2025.3581711](https://doi.org/10.1109/ACCESS.2025.3581711) | Benchmarking conventional ML and deployment-oriented metrics. |
| 17 | Impact of Data Leakage in Vibration Signals Used for Bearing Fault Diagnosis | DOI recovered in prior notes: [10.1109/ACCESS.2024.349771?](https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=Impact%20of%20Data%20Leakage%20in%20Vibration%20Signals%20Used%20for%20Bearing%20Fault%20Diagnosis); exact DOI suffix and title pairing must be verified. | Supports careful separation of recordings/windows and leakage-aware validation. |
| 18 | Simultaneous Energy Harvesting and Bearing Fault Detection Using Piezoelectric Cantilevers | Verified DOI: [10.1109/JIOT.2025.3600656](https://doi.org/10.1109/JIOT.2025.3600656) | Vibration-based fault sensing and energy-aware sensor systems; peripheral to this prototype. |

## Primary base paper (separate from the 18-paper IEEE selection)

T. Mian, A. Choudhary, S. Fatima, and B. K. Panigrahi, “Artificial Intelligence of Things Based Approach for Anomaly Detection in Rotating Machines,” *Computers & Electrical Engineering*, vol. 109, Art. 108760, July 2023. DOI: [10.1016/j.compeleceng.2023.108760](https://doi.org/10.1016/j.compeleceng.2023.108760).

This is the primary methodological base paper because it combines MPU6050 vibration sensing, Raspberry Pi 4B edge processing and machine-learning-based rotating-machine anomaly detection. **It is an Elsevier paper, not an IEEE paper.**

## Two additional IEEE comparison papers already analysed

1. S. Z. Ali et al., “Supervised Learning Approaches for Vibration Analysis and Anomaly Detection in Rotating Machines,” 2024 3rd International Conference on Emerging Trends in Electrical, Control, and Telecommunication Engineering (ETECTE). DOI: [10.1109/ETECTE63967.2024.10824020](https://doi.org/10.1109/ETECTE63967.2024.10824020).
2. S. Lee and T. Kim, “Hybrid Approach for Machine Anomaly Detection Across Diverse Operating Conditions: Combining Self-Supervised Learning With Vibration Statistics,” *IEEE Transactions on Instrumentation and Measurement*, vol. 74, Art. 3540215, 2025. DOI: [10.1109/TIM.2025.3573336](https://doi.org/10.1109/TIM.2025.3573336).

## How to use this register in the urgent project report

- Treat the list as the recovered selected set, not as proof that all 18 full texts have been uploaded or fully reviewed.
- The six papers already discussed in `LITERATURE_REVIEW.md` have fuller project-specific comparisons.
- For the remaining papers, write only short, conservative related-work statements until the original IEEE Xplore records/PDFs are checked.
- Do not invent missing author names, volume/issue/page numbers, years or DOI suffixes.
- Do not claim the project implements FFT, EEMD, CNN, GCN, entropy-based features, envelope analysis, self-supervised learning or energy harvesting. These belong to cited literature, not the final implementation.
- The final project uses six time-domain features (X/Y/Z RMS and peak-to-peak), Decision Tree / Random Forest / SVM comparison, and local Random Forest inference on Raspberry Pi 4.
- The project’s final dataset is six controlled 30%-PWM recordings (three NORMAL and three ABNORMAL), evaluated with Leave-One-Group-Out by recording. Keep this limitation clear when comparing published performance.

## Full-text file status

No publisher full-text PDFs for these 18 titles were present in the repository's research folder at the time this register was created. The register stores citation metadata and links only. If the user supplies licensed PDFs, they can be organized in a private/local research folder; do not place copyrighted PDFs in the public repository unless redistribution is permitted.
