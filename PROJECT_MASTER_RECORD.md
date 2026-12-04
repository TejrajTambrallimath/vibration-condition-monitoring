# Project Master Record

**Status:** Approved authoritative project record  
**Project title:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning  
**Project type/domain:** Application; Intelligent Computing

This document is the single source of truth for the approved project scope and verified implementation facts. If a future code revision or experiment differs from this record, document the difference and obtain confirmation before changing the approved description.

## 1. Project overview

The project develops a vibration-only experimental condition-monitoring prototype for a rotating DC motor. A Raspberry Pi 4 acquires three-axis acceleration data from a GY-521 breakout board marked MPU-6050. The experiment compares two controlled rotating-disc arrangements:

- **NORMAL:** balanced rotating-disc arrangement.
- **ABNORMAL:** magnets attached to the rotating disc to introduce imbalance.

Statistical time-domain features are extracted from vibration windows and supplied to machine-learning classifiers. The selected Random Forest model performs local inference on the Raspberry Pi, and the predicted condition is shown on a 16×2 LCD.

The prototype demonstrates classification of these two experimental conditions. It does not diagnose all vehicle faults, predict future failure time, or estimate remaining useful life.

## 2. Problem statement

Rotating machinery can experience abnormal operating conditions that alter its vibration characteristics. Continuous observation and manual inspection may not provide an efficient method for automatically identifying these changes. Therefore, an embedded condition-monitoring system is developed to acquire three-axis vibration data, extract meaningful statistical features and apply machine-learning algorithms to classify the observed condition of rotating machinery. The prototype demonstrates this approach using a DC motor with controlled rotating-disc imbalance.

## 3. Objectives

1. Acquire vibration data from rotating machinery using an accelerometer.
2. Analyse vibration characteristics under different machine conditions.
3. Apply machine-learning classification to distinguish normal and abnormal experimental conditions using an embedded system.
4. Display the predicted condition locally.

## 4. Hardware implementation

| Component | Approved implementation detail |
|---|---|
| Processing board | Raspberry Pi 4 |
| Vibration sensor module | GY-521 breakout board marked MPU-6050 |
| Motor | SSF RS-775-12V DC motor |
| Motor driver | L298N |
| Motor supply | MOSO switching adaptor, model MSP-C1500IC12.0-18W-IN; 12.0 V DC, 2.0 A output |
| Raspberry Pi supply | Model KSA-15E-051300HU; 5.1 V DC, 3.0 A output |
| Display | 16×2 LCD, direct GPIO 4-bit interface |
| Storage | microSD card |
| Experimental imbalance | Magnets attached to the rotating disc |

Motor RPM was not measured. Do not infer RPM from PWM duty settings. No calibration against a reference vibration instrument has been established.

## 5. GPIO and sensor configuration

The following assignments are from the project source-code configuration, using BCM numbering. They document software assignments; they are not an independent physical wiring inspection.

### LCD (4-bit mode)

| LCD signal | Raspberry Pi BCM GPIO |
|---|---:|
| RS | GPIO 6 |
| E | GPIO 22 |
| D4 | GPIO 5 |
| D5 | GPIO 13 |
| D6 | GPIO 26 |
| D7 | GPIO 20 |

### L298N motor driver

| Signal | Raspberry Pi BCM GPIO |
|---|---:|
| IN1 | GPIO 24 |
| IN2 | GPIO 23 |
| ENA | GPIO 25 |

PWM frequency in source code: 1 kHz. Motor-control code includes PWM duty settings of 30%, 50%, 70% and 90%; these are duty-cycle commands, not measured motor speeds.

### Accelerometer / I²C

- I²C bus: 1
- I²C address: 0x68
- Configured accelerometer range: ±4 g
- Sensitivity used: 8192 LSB/g
- CONFIG register setting: 0x03
- SMPLRT_DIV setting: 9
- ACCEL_CONFIG setting: 0x08

The PCB is documented as a GY-521 board marked MPU-6050. Do not equate the board marking with independently verified silicon identity.

## 6. Software and data-processing pipeline

1. Read X-, Y- and Z-axis acceleration samples over I²C.
2. Record timestamped samples in CSV format.
3. Divide recordings into non-overlapping windows of 100 samples.
4. Extract six time-domain features per window.
5. Compare Decision Tree, Random Forest and SVM classifiers.
6. Refit the selected Random Forest on the complete final feature dataset and save the model.
7. Load the saved model for live inference on the Raspberry Pi.
8. Display NORMAL or ABNORMAL on the 16×2 LCD.

The live inference program schedules samples toward a 100 Hz target using a monotonic clock and calculates the observed rate for each window. Do not claim perfectly uniform sampling.

## 7. Final dataset

The approved final feature-extraction workflow uses six recordings dated 2026-11-21, all recorded at a 30% PWM setting.

**NORMAL recordings**
- NORMAL_30PWM_20261121_011412.csv
- NORMAL_30PWM_20261121_011842.csv
- NORMAL_30PWM_20261121_012144.csv

**ABNORMAL recordings**
- ABNORMAL_30PWM_20261121_013804.csv
- ABNORMAL_30PWM_20261121_014105.csv
- ABNORMAL_30PWM_20261121_014351.csv

Each recording contains 6,000 samples over approximately 60 seconds. Total: 36,000 raw samples. The median sample interval is 0.01 seconds (approximately 100 Hz); individual intervals vary, so describe this as nominal/median 100 Hz rather than perfectly uniform sampling.

Raw CSV columns:
- timestamp
- elapsed_seconds
- accel_x_g
- accel_y_g
- accel_z_g

With 100-sample non-overlapping windows, each recording yields 60 windows. The final feature dataset has 360 windows: 180 NORMAL and 180 ABNORMAL, with 60 windows per recording.

## 8. Feature extraction

The six features are:

1. accel_x_g_rms
2. accel_x_g_peak_to_peak
3. accel_y_g_rms
4. accel_y_g_peak_to_peak
5. accel_z_g_rms
6. accel_z_g_peak_to_peak

For a window containing N samples x_i, RMS is calculated after removing the window mean:

RMS = sqrt((1/N) × sum((x_i − mean(x))²))

Peak-to-peak = maximum(x) − minimum(x)

No FFT or frequency-domain features are part of the final six-feature model.

## 9. Machine-learning models and validation

- Decision Tree: max_depth=4, random_state=42.
- Random Forest: 100 trees, max_depth=5, class_weight="balanced", random_state=42.
- SVM: RBF kernel with class_weight="balanced", in a StandardScaler pipeline.

Validation used Leave-One-Group-Out cross-validation with the recording filename as the group. Each fold holds out one complete recording and trains on the other five. Windows from one recording are not split between training and test data within a fold.

The approved final model-comparison output reports 100% accuracy, precision, recall and F1-score for the ABNORMAL class for all three models. All three models tie on the reported metrics. Random Forest was refitted on all 360 windows and saved for live inference; do not claim it achieved superior validation accuracy.

## 10. Live demonstration

The project record reports ten consecutive NORMAL predictions on the NORMAL setup and ten consecutive ABNORMAL predictions on the ABNORMAL setup using the final November model. This is a short live demonstration, not a large-scale reliability study.

## 11. Additional operating observations and limitations

Project notes report:
- At 50% PWM, the ABNORMAL setup showed severe shaking and clipping was observed.
- At 70% PWM, NORMAL live observations were recorded, but not a matching 60-second dataset.
- At 90% PWM, NORMAL was sometimes classified as ABNORMAL and an I²C I/O error was reported.

These are observations, not systematic multi-speed validation. The cause of clipping has not been confirmed. The 90% observation suggests that operating-speed changes may affect classification; no RPM measurement or systematic speed-normalised evaluation is available.

Other limitations:
- Only two controlled conditions were modelled: balanced and magnet-induced imbalance.
- Only six independent recordings were used in the final grouped validation (three per class).
- No reference-instrument calibration was established.
- No measured inference-latency, RAM, uptime or industrial deployment benchmark is available.
- Raspberry Pi OS version and Python version have not been confirmed.

## 12. Research contribution (appropriately scoped)

The project contribution is an implemented educational prototype combining:
- Raspberry Pi 4-based three-axis vibration acquisition.
- Controlled balanced/imbalanced rotating-disc experiment.
- Six interpretable time-domain vibration features.
- Comparative evaluation of Decision Tree, Random Forest and SVM.
- Recording-wise grouped validation on the collected dataset.
- Local Random Forest inference and LCD condition display.

This is an application and experimental implementation, not a claim of a novel machine-learning algorithm.

## 13. Safe wording for academic writing

Use:
- “vibration-based condition monitoring”
- “classification of balanced and magnet-induced imbalanced operating conditions”
- “controlled rotating-machinery prototype”
- “recording-wise validation on six experimental recordings”

Avoid unsupported claims such as:
- complete vehicle health diagnosis
- prediction of future failure or remaining useful life
- industrial-grade accuracy or generalisation
- superiority of Random Forest over the other evaluated models
- exact motor RPM or perfectly uniform sampling
- novelty as the first MPU-6050/Raspberry Pi vibration-monitoring system

## 14. Change-control rule

When adding a new dataset, model, sensor, motor, operating speed, fault condition or hardware revision:
1. Preserve the original files and record the new experiment separately.
2. Record date, setup, sampling settings and procedure.
3. Update the dataset inventory and validation description.
4. Re-run evaluation using a leakage-aware split.
5. Update this master record only after the change is verified and approved.
