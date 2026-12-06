# Evidence Index

**Purpose:** Map important project statements to the repository evidence that supports them.  
**Use with:** [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md) and [PROJECT_FACTS.md](PROJECT_FACTS.md).  
**Evidence rule:** A filename alone is not proof that a file supports a claim. Open and inspect the referenced source before quoting detailed values in academic work. Distinguish source-code configuration, recorded data, calculated results, project notes and interpretation.

## 1. Project scope and experimental conditions

| Claim or detail | Primary evidence | What it supports | Caution |
|---|---|---|---|
| Project is a vibration-only rotating DC motor prototype | [Project Master Record](PROJECT_MASTER_RECORD.md), [Final Implementation README](final_implementation/README.md), [Architecture](final_implementation/ARCHITECTURE.md) | Approved scope and two-class experiment | Do not describe it as complete vehicle diagnostics |
| NORMAL is balanced disc; ABNORMAL is magnet-induced imbalance | [Project Master Record](PROJECT_MASTER_RECORD.md), [Final recordings README](final_implementation/recordings/README.md), six raw recordings listed in Section 3 | Experimental class definitions and dataset labels | This represents the controlled setup, not every real-world fault |
| Hardware component identities and power-supply ratings | [Project Master Record](PROJECT_MASTER_RECORD.md) | Approved component descriptions and recorded adapter ratings | Treat board marking as GY-521 / MPU-6050; do not claim independent silicon verification |

## 2. Hardware and software configuration

| Claim or detail | Primary evidence | What it supports | Caution |
|---|---|---|---|
| Accelerometer I²C configuration, address and scale | [Sensor reader](final_implementation/mpu6050/reader.py), [Project Master Record](PROJECT_MASTER_RECORD.md) | Register configuration and software conversion settings | Source-code settings do not prove physical wiring or sensor calibration |
| LCD GPIO assignments and interface | [LCD driver](final_implementation/lcd.py), [Project Master Record](PROJECT_MASTER_RECORD.md) | Direct 4-bit LCD software pin assignments | BCM assignments are taken from code, not an independent wiring inspection |
| L298N control pins and PWM configuration | [Motor controller](final_implementation/motor/controller.py), [Motor program](final_implementation/motor/motor.py), [Project Master Record](PROJECT_MASTER_RECORD.md) | Motor-control implementation and configured PWM | PWM duty cycle is not measured RPM |
| End-to-end acquisition and live inference flow | [Live monitor](final_implementation/live_vibration_monitor_final.py), [Architecture](final_implementation/ARCHITECTURE.md) | Live sampling, feature generation, model inference and display sequence | Do not infer unmeasured latency or perfectly uniform sampling |
| Dependencies declared for final implementation | [Requirements](final_implementation/requirements.txt), [Sensor reader](final_implementation/mpu6050/reader.py), [LCD driver](final_implementation/lcd.py) | Declared Python packages and imports visible in source | Check Raspberry Pi OS-provided hardware libraries separately; sensor code imports `smbus`, GPIO code imports `RPi.GPIO` |

## 3. Dataset evidence

The final workflow uses the following six recordings, all collected at 30% PWM on 2026-11-21:

| Recording | Class |
|---|---|
| [NORMAL_30PWM_20261121_011412.csv](final_implementation/recordings/NORMAL_30PWM_20261121_011412.csv) | NORMAL |
| [NORMAL_30PWM_20261121_011842.csv](final_implementation/recordings/NORMAL_30PWM_20261121_011842.csv) | NORMAL |
| [NORMAL_30PWM_20261121_012144.csv](final_implementation/recordings/NORMAL_30PWM_20261121_012144.csv) | NORMAL |
| [ABNORMAL_30PWM_20261121_013804.csv](final_implementation/recordings/ABNORMAL_30PWM_20261121_013804.csv) | ABNORMAL |
| [ABNORMAL_30PWM_20261121_014105.csv](final_implementation/recordings/ABNORMAL_30PWM_20261121_014105.csv) | ABNORMAL |
| [ABNORMAL_30PWM_20261121_014351.csv](final_implementation/recordings/ABNORMAL_30PWM_20261121_014351.csv) | ABNORMAL |

Additional dataset evidence:

- [Recordings folder guide](final_implementation/recordings/README.md) — dataset folder description.
- [Feature extraction script](final_implementation/extract_final_features.py) — source for windowing and six-feature calculation.
- [Final feature dataset](final_implementation/results/final_vibration_features.csv) — generated feature rows.

The approved project record reports 6,000 samples per recording, approximately 60 seconds per recording, 36,000 raw samples total, 60 windows per recording and 360 feature windows total (180 per class). The median interval is 0.01 seconds; describe the sampling rate as nominal/median approximately 100 Hz, not perfectly uniform.

## 4. Feature extraction evidence

| Claim or detail | Primary evidence | What it supports |
|---|---|---|
| 100-sample non-overlapping windows | [Feature extraction script](final_implementation/extract_final_features.py) | Window size and extraction workflow |
| Six time-domain features | [Feature extraction script](final_implementation/extract_final_features.py), [Feature dataset](final_implementation/results/final_vibration_features.csv) | X/Y/Z RMS and peak-to-peak feature columns |
| RMS and peak-to-peak definitions | [Project Facts](PROJECT_FACTS.md), [Feature extraction script](final_implementation/extract_final_features.py) | Mathematical description and implementation |

The final model does not use FFT or other frequency-domain features.

## 5. Machine-learning and evaluation evidence

| Claim or detail | Primary evidence | What it supports | Caution |
|---|---|---|---|
| Decision Tree, Random Forest and SVM comparison | [Training/evaluation script](final_implementation/train_final_models.py) | Model definitions and evaluation workflow | Read the script before quoting exact parameters |
| Recording-wise Leave-One-Group-Out validation | [Training/evaluation script](final_implementation/train_final_models.py), [Model comparison](final_implementation/results/model_comparison.csv) | Grouping by recording and fold-level evaluation outputs | Validation has six independent recordings, three per class |
| Reported 100% metrics for all three models | [Model comparison CSV](final_implementation/results/model_comparison.csv) | Reported accuracy, precision, recall and F1 values | Applies only to the controlled six-recording dataset; does not establish generalisation |
| Per-model predictions and confusion matrices | [Results folder](final_implementation/results/README.md) and individual CSV files in [results](final_implementation/results/) | Fold-level prediction and confusion-matrix artefacts | Interpret alongside the grouped validation design |
| Saved Random Forest used for live inference | [Model-save script](final_implementation/save_final_rf_model.py), [Saved model](final_implementation/ml_model/final_vibration_condition_rf.pkl), [Live monitor](final_implementation/live_vibration_monitor_final.py) | Model creation, stored bundle and runtime loading | Random Forest tied on reported validation metrics; do not say it was selected for higher accuracy |

## 6. Live demonstration and operating observations

| Claim or detail | Evidence source | Evidence status |
|---|---|---|
| Ten consecutive NORMAL and ten consecutive ABNORMAL live predictions | [Project Master Record](PROJECT_MASTER_RECORD.md) | Project-record summary of a short demonstration |
| 50%, 70% and 90% PWM observations | [Project Master Record](PROJECT_MASTER_RECORD.md) | Project notes/log summary; not systematic multi-speed validation |

Do not present these observations as a complete multi-speed dataset. The cause of clipping at 50% PWM has not been confirmed. At 90% PWM, occasional NORMAL-to-ABNORMAL predictions and an I²C I/O error were reported; no measured RPM or speed-normalised evaluation is available.

## 7. Results and claims that must remain qualified

- The 100% validation metrics are supported by the final model-comparison output, but only for the six controlled recordings and the stated recording-wise validation.
- There are three independent recordings per class. Window count must not be confused with independent recording count.
- No reference-instrument vibration calibration is established.
- No measured inference latency, RAM use, uptime or industrial deployment benchmark is established.
- No future failure-time or remaining-useful-life prediction is implemented.
- No claim of broad vehicle diagnosis, all-fault diagnosis, industrial-grade generalisation or novel ML algorithm is supported.

## 8. Earlier experiments and repository-version conflicts

The root-level scripts, datasets and model files may belong to earlier development stages. See [REPOSITORY_STATUS.md](REPOSITORY_STATUS.md) before citing root-level artefacts.

In particular:
- Earlier root-level feature extraction may use nine features rather than the final six.
- Earlier live inference may use a different sampling schedule.
- Earlier independent-test outputs must remain separate from the final November grouped-validation dataset.
- Do not combine old and final data/results without an explicit, verified analysis.

## 9. Research literature evidence

Research-paper claims must be supported by the original publisher record or the paper itself, not merely by a filename, search snippet or an unverified bibliography entry.

For every paper used in a report or manuscript, verify:
- Exact title and author list.
- Journal or conference name and publication type.
- Year, volume/issue/pages or article number where available.
- DOI and publisher landing page.
- The specific method, dataset, metrics and limitations actually stated in the paper.

Do not commit copyrighted full-text papers unless redistribution is permitted. Store bibliographic metadata, DOI links, permitted notes and the user's own literature synthesis instead.

## 10. Evidence update procedure

When a new experiment or code revision is added:

1. Preserve the original raw files and label the new experiment clearly.
2. Record date, hardware setup, operating condition, PWM duty setting, sampling configuration and procedure.
3. Link the new raw data, processing script, feature output, model configuration and evaluation results.
4. State whether the evidence is source-code configuration, recorded measurement, calculated result, observation or interpretation.
5. Re-run a leakage-aware evaluation appropriate to the experimental grouping.
6. Update this index only after the files have been inspected.
7. Update [PROJECT_MASTER_RECORD.md](PROJECT_MASTER_RECORD.md) only after the change is verified and approved.

## 11. Related project documents

- [Project Master Record](PROJECT_MASTER_RECORD.md)
- [Project Facts](PROJECT_FACTS.md)
- [AI Context Guide](AI_CONTEXT.md)
- [Repository Status](REPOSITORY_STATUS.md)
- [Final Implementation README](final_implementation/README.md)
- [System Architecture](final_implementation/ARCHITECTURE.md)
- [Setup and Execution Guide](final_implementation/SETUP.md)
