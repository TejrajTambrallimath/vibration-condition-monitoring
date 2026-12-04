# Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning

A Raspberry Pi 4-based experimental prototype that monitors three-axis vibration from a rotating DC motor and classifies the observed operating condition as **NORMAL** or **ABNORMAL** using machine-learning models.

> **Authoritative project scope:** This repository documents a controlled rotating-machinery experiment. NORMAL represents the balanced rotating-disc arrangement; ABNORMAL represents an intentionally imbalanced disc created by attaching magnets. It is not a complete vehicle diagnostic system and does not estimate remaining useful life or predict the time of future failure.

## Start here

1. [Project Master Record](PROJECT_MASTER_RECORD.md) — authoritative description of the approved project and verified implementation.
2. [AI Context Guide](AI_CONTEXT.md) — instructions for AI tools preparing reports, papers, presentations and viva material from this repository.
3. [Repository Status and Evidence Notes](REPOSITORY_STATUS.md) — distinguishes the approved final project record from older code/data iterations currently present in this repository.

## Project at a glance

- **Processing platform:** Raspberry Pi 4
- **Vibration sensor module:** GY-521 board marked MPU-6050
- **Machine:** SSF RS-775-12V DC motor
- **Motor driver:** L298N
- **Experimental conditions:** balanced disc (NORMAL) and magnet-induced imbalance (ABNORMAL)
- **Signal axes:** X, Y and Z acceleration
- **Features:** per-axis RMS and peak-to-peak values (six time-domain features)
- **Models compared:** Decision Tree, Random Forest and Support Vector Machine (SVM)
- **Live output:** local prediction displayed on a 16×2 LCD

## High-level workflow

1. Acquire three-axis accelerometer readings on the Raspberry Pi over I²C.
2. Record timestamped vibration samples.
3. Divide recordings into non-overlapping windows of 100 samples.
4. Extract RMS and peak-to-peak features for each axis.
5. Compare Decision Tree, Random Forest and SVM using recording-wise validation.
6. Use the saved Random Forest model for local live inference and show NORMAL/ABNORMAL on the LCD.

## Verified final dataset and evaluation summary

The approved final project record describes six recordings collected at a 30% motor PWM setting: three NORMAL and three ABNORMAL. Each recording contains 6,000 samples (approximately 60 seconds), giving 36,000 raw samples. With 100-sample non-overlapping windows, the feature dataset contains 360 windows: 180 per class.

The final model comparison used Leave-One-Group-Out validation with recording filename as the group. The reported accuracy, precision, recall and F1-score were 100% for Decision Tree, Random Forest and SVM on these six controlled recordings. All three models tied; Random Forest was selected for the saved live-inference implementation, not because it had a higher validation accuracy.

**Interpretation:** These results apply to this small, controlled experimental dataset. There are only three independent recordings per class, so the results do not establish generalisation to other motors, machines, speeds, fault types or industrial environments.

## Hardware and software

See [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md) for the approved hardware list, source-code GPIO assignments, sensor configuration, feature definitions and known limitations. The Python source files and supporting data already in this repository include development iterations; consult [REPOSITORY_STATUS.md](REPOSITORY_STATUS.md) before treating any particular script or result file as the final November 2026 implementation.

## Reproducibility and responsible use

- Do not describe this controlled imbalance experiment as comprehensive vehicle-health diagnosis.
- Do not call the classifier predictive maintenance or remaining-useful-life prediction.
- Do not claim that 100% validation accuracy proves universal or industrial performance.
- Preserve raw recordings separately from processed features.
- Record future changes to hardware, code, datasets, model parameters and validation procedures.
- Do not commit passwords, API keys, private credentials or copyrighted papers that you are not permitted to redistribute.

## Repository contents

The repository currently contains Python acquisition, motor/LCD control, feature extraction, model training and evaluation scripts, plus datasets and result artefacts. Some files reflect earlier development stages. The repository status document identifies this distinction and should be updated whenever the final verified implementation files are added.

## Citation and academic use

Use the project title and implementation facts in the Project Master Record. Cite external research papers using their verified bibliographic records and DOI links; a GitHub copy of this project is not a substitute for citing the original research literature.
