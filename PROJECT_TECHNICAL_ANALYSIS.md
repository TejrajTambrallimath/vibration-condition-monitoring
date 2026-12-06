# Full Project Technical Analysis

**Project:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning  
**Status:** Analysis based on the approved Project Master Record and the current `final_implementation/` files in the repository.  
**Authority:** `PROJECT_MASTER_RECORD.md` remains the approved source of truth. This analysis identifies discrepancies; it does not silently alter the master record.

## 1. Project scope

The implemented system is a controlled, vibration-only condition-monitoring prototype for a rotating DC motor. It distinguishes:
- **NORMAL:** balanced rotating-disc arrangement.
- **ABNORMAL:** magnets attached to the disc to introduce imbalance.

The output is a local NORMAL/ABNORMAL classification. It is not a comprehensive vehicle-health diagnostic system, a bearing/gear fault classifier, a failure-time predictor or a remaining-useful-life estimator.

## 2. Hardware and signal path

| Element | Implementation recorded |
|---|---|
| Processing board | Raspberry Pi 4 |
| Vibration module | GY-521 board marked MPU-6050 |
| Motor | SSF RS-775-12V DC motor |
| Driver | L298N |
| Display | 16×2 LCD, direct GPIO 4-bit interface |
| Motor supply | MOSO MSP-C1500IC12.0-18W-IN, 12.0 V DC, 2.0 A |
| Pi supply | KSA-15E-051300HU, 5.1 V DC, 3.0 A |
| Test condition change | Magnets attached to rotating disc to introduce imbalance |
| Storage | Raspberry Pi microSD |

The signal path is: rotating motor/disc → three-axis accelerometer → I²C → Raspberry Pi → windowing/features → trained classifier → terminal and LCD.

The GPIO assignments documented in `PROJECT_MASTER_RECORD.md` are source-code BCM assignments, not an independent wiring inspection. Motor RPM was not measured; PWM duty must not be described as RPM. No calibrated reference vibration instrument was used.

## 3. Sensor configuration and identity caveat

The final reader uses I²C bus 1, address 0x68, ±4 g range and 8192 LSB/g conversion. It writes CONFIG=0x03, SMPLRT_DIV=9 and ACCEL_CONFIG=0x08. The source reader does not read or log WHO_AM_I.

**Identity needs one final confirmation:** the approved master record describes the PCB as a GY-521 board marked MPU-6050, while an earlier project note reports WHO_AM_I=0x70, which is consistent with an MPU-6500 identity rather than the MPU-6050's usual 0x68 identity. Until the actual register read is preserved as evidence, use “GY-521 accelerometer module marked MPU-6050” or “MPU-6050/MPU-6500-compatible module” and do not state the silicon identity as verified. Do not change the approved master record without confirmation.

## 4. Acquisition and dataset

The final primary dataset consists of six recordings dated 2026-11-21, all collected at 30% PWM:
- Three NORMAL recordings.
- Three ABNORMAL recordings.
- 6,000 samples per recording, approximately 60 seconds each.
- 36,000 raw samples total.
- Median sample interval approximately 0.01 s (nominal/median 100 Hz); intervals vary.

Raw columns: timestamp, elapsed_seconds, accel_x_g, accel_y_g, accel_z_g.

The six final CSVs are in `final_implementation/recordings/`. The recording filename is retained as the group identifier for validation.

## 5. Windowing and feature extraction

Each recording is split into non-overlapping windows of 100 samples. Six features are calculated for each window:
- X RMS and X peak-to-peak.
- Y RMS and Y peak-to-peak.
- Z RMS and Z peak-to-peak.

For each axis, the implementation subtracts the window mean before RMS calculation:
\[
\mathrm{RMS}=\sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\bar{x})^2}
\]
Peak-to-peak is max(x) − min(x); subtracting a constant mean does not change this range.

Each recording yields 60 windows. The feature table therefore contains 360 windows: 180 NORMAL and 180 ABNORMAL, with 60 windows per recording. The final model does not use FFT or frequency-domain features, despite those being present in some literature and earlier project discussions.

## 6. Machine-learning pipeline

Three classifiers are evaluated:
- Decision Tree: max_depth=4, random_state=42.
- Random Forest: 100 trees, max_depth=5, class_weight=balanced, random_state=42.
- SVM: RBF kernel with class_weight=balanced and StandardScaler pipeline.

Validation uses Leave-One-Group-Out cross-validation with recording filename as the group. One entire recording is held out per fold; windows from the held-out recording are not used for training in that fold.

The saved Random Forest is then refitted on all 360 feature windows for deployment. That final fit is for live inference, not an independent performance test.

## 7. Reported results and correct interpretation

The committed `final_implementation/results/model_comparison.csv` reports 1.00 (100%) accuracy, ABNORMAL precision, recall and F1 for all three models. All three models tie on these reported metrics. Random Forest is used for the live implementation; do not claim it is more accurate than Decision Tree or SVM.

The result applies only to the six controlled recordings, two experimental conditions and one 30% PWM setting. There are only three independent recordings per class. It does not prove generalisation to other motors, measured RPMs, fault types or industrial environments.

The project notes also mention shaking/clipping at 50% PWM and occasional NORMAL-to-ABNORMAL predictions/I²C errors at 90% PWM. These are observations, not a systematic multi-speed dataset or validation.

## 8. Live embedded inference

The live script loads the saved model bundle, checks feature order, collects 100 samples, computes the same six features, predicts locally and displays NORMAL/ABNORMAL on the LCD and terminal. It uses a monotonic clock to schedule toward 100 Hz and calculates an observed rate per window. This is a target sampling schedule, not proof of perfectly uniform acquisition.

No measured inference latency, RAM use, long-duration uptime or industrial deployment benchmark is currently documented.

## 9. Code-level audit observations

1. **Training output-path mismatch (fix applied):** the training script originally wrote its outputs to `results/final_model_results/`, while the committed final artifacts and setup guide refer to `results/`. The script should write to the documented final results directory.
2. **Dependency documentation:** `requirements.txt` lists NumPy, pandas, scikit-learn and joblib. The runtime also imports `smbus` and `RPi.GPIO`; these are Raspberry Pi/OS-specific dependencies and must be documented separately in setup instructions.
3. **Sensor identity:** the current reader does not verify WHO_AM_I. Preserve the identity caveat above.
4. **Reproduction environment:** Python, Raspberry Pi OS and scikit-learn versions are not recorded. Pickle/joblib compatibility can depend on package versions.
5. **Motor control:** the final live monitor script reads the sensor and predicts; it does not itself start or regulate the motor. Describe motor actuation/control separately from the live inference loop.
6. **Sampling:** state nominal/target/median 100 Hz, not perfectly uniform 100 Hz.

## 10. Final limitations

- Two controlled conditions only: balanced and magnet-induced imbalance.
- Six independent recordings in the final grouped evaluation (three per class).
- One final PWM setting (30%); no measured RPM.
- No reference-instrument calibration.
- No systematic multi-speed or multi-fault validation.
- No inference-latency, RAM, uptime or industrial testing.
- No RUL or time-to-failure modelling.
- Sensor silicon identity and exact software environment require confirmation.

## 11. Defensible contribution statement

This work presents a Raspberry Pi 4-based experimental prototype for classifying balanced and magnet-induced imbalanced rotating-disc conditions using three-axis accelerometer data. It extracts six transparent time-domain features, compares Decision Tree, Random Forest and RBF-SVM using recording-wise Leave-One-Group-Out validation, and demonstrates local Random Forest inference with terminal and LCD output. The reported 100% metrics are preliminary results on six controlled recordings at one PWM setting; they are not evidence of universal fault-diagnosis performance.
