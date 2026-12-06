# Project Facts

**Purpose:** Quick-reference technical facts for understanding and analysing this project.  
**Authority:** The approved `PROJECT_MASTER_RECORD.md` remains the single source of truth. This file is a concise index, not a replacement for the master record.  
**Project title:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning

## 1. Project identity and scope

This is a vibration-only experimental condition-monitoring prototype for a rotating DC motor.

It classifies two controlled rotating-disc arrangements:

- **NORMAL:** balanced rotating-disc arrangement.
- **ABNORMAL:** magnets attached to the rotating disc to introduce imbalance.

The project demonstrates acquisition of three-axis vibration data, extraction of statistical time-domain features, machine-learning classification and local display of the predicted condition.

It is not a complete vehicle diagnostic system. It does not diagnose all machinery faults, predict future failure time or estimate remaining useful life (RUL). It does not claim a novel machine-learning algorithm or industrial-grade performance.

## 2. Hardware

| Item | Verified project detail |
|---|---|
| Processing platform | Raspberry Pi 4 |
| Vibration sensor board | GY-521 breakout board marked MPU-6050 |
| Motor | SSF RS-775-12V DC motor |
| Motor driver | L298N |
| Display | 16×2 LCD, direct GPIO 4-bit interface |
| Experimental setup | Rotating disc in balanced and magnet-induced imbalanced arrangements |
| Storage | microSD card |
| Motor supply | MOSO switching adaptor, model MSP-C1500IC12.0-18W-IN; 12.0 V DC, 2.0 A output |
| Raspberry Pi supply | Model KSA-15E-051300HU; 5.1 V DC, 3.0 A output |

The PCB is marked GY-521 / MPU-6050. Do not claim that the silicon identity has been independently verified beyond the project record.

Motor RPM was not measured. PWM duty-cycle settings must not be reported as measured motor speeds. No calibration against a reference vibration instrument has been established.

## 3. Source-code pin and sensor configuration

The following are software assignments found in the project source code, using Raspberry Pi BCM numbering. They are not an independent physical wiring inspection.

### LCD

| LCD signal | BCM GPIO |
|---|---:|
| RS | 6 |
| E | 22 |
| D4 | 5 |
| D5 | 13 |
| D6 | 26 |
| D7 | 20 |

### L298N motor driver

| Driver signal | BCM GPIO |
|---|---:|
| IN1 | 24 |
| IN2 | 23 |
| ENA | 25 |

Motor-control source uses a 1 kHz PWM frequency.

### Accelerometer / I²C

| Setting | Source-code configuration |
|---|---|
| I²C bus | 1 |
| Device address | 0x68 |
| Accelerometer range | ±4 g |
| Sensitivity conversion | 8192 LSB/g |
| CONFIG register | 0x03 |
| SMPLRT_DIV register | 9 |
| ACCEL_CONFIG register | 0x08 |

The final reader imports `smbus`; the LCD and motor-control code import `RPi.GPIO`.

## 4. Software pipeline

1. Read X-, Y- and Z-axis acceleration samples from the sensor over I²C.
2. Record timestamped vibration samples in CSV files.
3. Divide recordings into non-overlapping windows of 100 samples.
4. Calculate six statistical time-domain features.
5. Compare Decision Tree, Random Forest and Support Vector Machine (SVM).
6. Refit the Random Forest on the complete final feature dataset and save the model bundle.
7. Load the saved model for local live inference on the Raspberry Pi.
8. Display NORMAL or ABNORMAL on the LCD and terminal.

### Key final implementation files

All paths below are relative to `final_implementation/`.

| File | Role |
|---|---|
| `mpu6050/reader.py` | I²C accelerometer configuration and reading |
| `motor/controller.py` | Reusable motor direction, PWM and stop functions |
| `motor/motor.py` | Interactive motor-control program |
| `lcd.py` | Direct 4-bit LCD interface |
| `extract_final_features.py` | Extracts six features from the six final recordings |
| `train_final_models.py` | Recording-wise model comparison and evaluation |
| `save_final_rf_model.py` | Fits and saves the final Random Forest bundle |
| `live_vibration_monitor_final.py` | Live feature extraction, RF inference and display |
| `requirements.txt` | Lists the four Python packages currently declared for the final implementation |

The final sensor reader imports `smbus`, while the LCD and motor-control modules import `RPi.GPIO`. These Raspberry Pi hardware-interface dependencies must be available on the target OS. Do not assume that the four-line Python requirements file installs them.

## 5. Feature definitions

Each 100-sample window produces six features:

1. `accel_x_g_rms`
2. `accel_x_g_peak_to_peak`
3. `accel_y_g_rms`
4. `accel_y_g_peak_to_peak`
5. `accel_z_g_rms`
6. `accel_z_g_peak_to_peak`

For a window with samples (x_i) and mean ̅x:

`RMS = sqrt((1/N) * sum((x_i - mean(x))^2))`

`Peak-to-peak = max(x) - min(x)`

RMS is calculated after subtracting the window mean. Peak-to-peak is calculated as maximum minus minimum; subtracting the mean would not change this range. The final model uses time-domain features only; FFT/frequency-domain features are not part of the final six-feature model.

## 6. Final dataset

The final feature-extraction workflow uses six recordings collected on 2026-11-21, all at a 30% PWM duty setting.

### NORMAL
- `NORMAL_30PWM_20261121_011412.csv`
- `NORMAL_30PWM_20261121_011842.csv`
- `NORMAL_30PWM_20261121_012144.csv`

### ABNORMAL
- `ABNORMAL_30PWM_20261121_013804.csv`
- `ABNORMAL_30PWM_20261121_014105.csv`
- `ABNORMAL_30PWM_20261121_014351.csv`

Each recording contains 6,000 samples over approximately 60 seconds. Total raw samples: 36,000.

The median sample interval is 0.01 seconds (approximately 100 Hz). Individual intervals vary, so describe the sampling as nominal/median approximately 100 Hz, not perfectly uniform.

Each recording produces 60 non-overlapping 100-sample windows. The final feature dataset contains:

- 360 windows in total
- 180 NORMAL windows
- 180 ABNORMAL windows
- 60 windows per recording

Raw CSV columns: `timestamp`, `elapsed_seconds`, `accel_x_g`, `accel_y_g`, `accel_z_g`.

## 7. Machine-learning methods and validation

| Model | Configuration |
|---|---|
| Decision Tree | `max_depth=4`, `random_state=42` |
| Random Forest | 100 trees, `max_depth=5`, `class_weight="balanced"`, `random_state=42` |
| SVM | RBF kernel, `class_weight="balanced"`, with `StandardScaler` pipeline |

Evaluation uses Leave-One-Group-Out cross-validation, with the recording filename as the group. Each fold holds out one complete recording and trains on the other five. Windows from the same recording are not split between training and test sets within a fold.

The final comparison CSV reports 100% accuracy, ABNORMAL precision, ABNORMAL recall and ABNORMAL F1-score for all three models on these six controlled recordings. All three models tie on the reported metrics.

The Random Forest was refitted on all 360 feature windows and saved for live inference. It was not selected because it had higher validation accuracy.

## 8. Live demonstration and operating observations

The project record reports ten consecutive NORMAL predictions on the NORMAL setup and ten consecutive ABNORMAL predictions on the ABNORMAL setup using the final November model. This is a short live demonstration, not a large-scale reliability study.

Additional project notes report:
- At 50% PWM, the ABNORMAL setup showed severe shaking and clipping was observed.
- At 70% PWM, NORMAL live observations were recorded, but no matching 60-second dataset was collected.
- At 90% PWM, the NORMAL setup was sometimes classified as ABNORMAL and an I²C I/O error was reported.

These are observations, not systematic multi-speed validation. The cause of clipping has not been confirmed. The 90% observation suggests operating-condition dependence, but no RPM measurement or systematic speed-normalised evaluation is available.

## 9. Results interpretation and limitations

The reported 100% metrics apply only to the six controlled recordings used in recording-wise validation. There are only three independent recordings per class. These results do not establish generalisation to other motors, machines, speeds, fault types or industrial environments.

Other limitations:
- Only balanced and magnet-induced imbalanced conditions were modelled.
- No reference-instrument calibration was established.
- No measured inference-latency, RAM, uptime or industrial deployment benchmark is available.
- Raspberry Pi OS and Python versions have not been confirmed.
- Do not merge earlier independent-test results with the final November grouped-validation dataset.

## 10. Repository navigation

- [Project Master Record](PROJECT_MASTER_RECORD.md) — authoritative approved scope and detailed technical facts.
- [AI Context Guide](AI_CONTEXT.md) — guidance for AI-assisted work.
- [Repository Status](REPOSITORY_STATUS.md) — known differences between earlier repository files and the approved final implementation.
- [Final Implementation](final_implementation/README.md) — final implementation overview.
- [Architecture](final_implementation/ARCHITECTURE.md) — system architecture and working flow.
- [Setup Guide](final_implementation/SETUP.md) — current setup and execution notes.
- [Final Feature Dataset](final_implementation/results/final_vibration_features.csv).
- [Model Comparison](final_implementation/results/model_comparison.csv).
- [Saved Random Forest Model](final_implementation/ml_model/final_vibration_condition_rf.pkl).

## 11. Evidence and change-control rules

- Treat `PROJECT_MASTER_RECORD.md` as the authoritative approved project record.
- Inspect the relevant code, CSVs and results before making detailed claims.
- Distinguish measured facts, project observations, interpretations and proposed future work.
- Do not invent specifications, wiring checks, calibration, results, citations or experimental outcomes.
- Preserve earlier experiments separately and label their development stage.
- For new experiments, record the date, setup, PWM setting, sampling settings and procedure; preserve raw data; use recording-wise or otherwise leakage-aware validation; and update the master record only after verification and approval.
