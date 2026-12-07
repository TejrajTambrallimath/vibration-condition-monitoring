# Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning

A Raspberry Pi 4-based experimental prototype that monitors three-axis vibration from a rotating DC motor and classifies two controlled operating conditions as **NORMAL** or **ABNORMAL** using machine-learning models.

> **Approved scope:** NORMAL is a balanced rotating-disc arrangement; ABNORMAL is an intentionally imbalanced disc created by attaching magnets. This is a controlled rotating-machinery experiment, not a complete vehicle diagnostic system. It does not estimate remaining useful life or predict future failure time.

## Start here — especially for AI report generation

Follow this order:
1. [Project Master Record](PROJECT_MASTER_RECORD.md) — single source of truth for approved scope and implementation facts.
2. [File Authority Index](FILE_AUTHORITY_INDEX.md) — identifies final, supporting, legacy and unverified files.
3. [Report Generation Guide](REPORT_GENERATION_GUIDE.md) — instructions for another AI to generate an accurate project report from this repository.
4. [AI Context Guide](AI_CONTEXT.md) — concise rules for AI assistants.
5. [Repository Status](REPOSITORY_STATUS.md) — known verification gaps.

## Which files are final?

- **Canonical final implementation:** [`final_implementation/`](final_implementation/README.md)
- **Research library:** [`research/`](research/README.md)
- **Earlier development files:** retained for history; treat as LEGACY unless the [File Authority Index](FILE_AUTHORITY_INDEX.md) explicitly says otherwise.
- **Actual hardware photographs:** upload genuine project photographs to [`final_implementation/hardware_photos/`](final_implementation/hardware_photos/README.md).
- **Approved circuit diagrams:** store in [`final_implementation/circuit_diagrams/`](final_implementation/circuit_diagrams/README.md).
- **Technical diagrams:** store approved figures in [`final_implementation/diagrams/`](final_implementation/diagrams/README.md).

Do not assume a file is final merely because it is in the repository. Do not use older root-level scripts, datasets or model files as final evidence without checking their classification.

## Project at a glance

- Processing platform: Raspberry Pi 4
- Sensor module: GY-521 board marked MPU-6050
- Machine: SSF RS-775-12V DC motor
- Motor driver: L298N
- Conditions: balanced disc (NORMAL) and magnet-induced imbalance (ABNORMAL)
- Signal axes: X, Y and Z acceleration
- Features: per-axis RMS and peak-to-peak (six time-domain features)
- Models compared: Decision Tree, Random Forest and SVM
- Live output: local prediction on 16×2 LCD and Raspberry Pi terminal

## Final dataset and reported evaluation

The approved final dataset consists of six recordings collected on 2026-11-21 at 30% PWM: three NORMAL and three ABNORMAL. Each recording contains 6,000 samples (approximately 60 seconds), giving 36,000 raw samples. Non-overlapping 100-sample windows produce 360 feature windows: 180 per class.

Leave-One-Group-Out validation uses original recording filename as the group. Reported accuracy, precision, recall and F1-score are 100% for all three models on this collected controlled dataset. All three models tied; Random Forest was selected for the live implementation, not because it achieved higher validation accuracy.

These results are limited to six independent recordings, three per class, at one PWM setting. They do not establish generalisation to other motors, machines, speeds, faults or industrial environments.

## Research

The [research library](research/README.md) contains the base-paper analysis and literature comparisons. The current literature review has six sufficiently verified papers. The historical locked 18-paper list has not yet been fully reconciled against all original PDFs/DOIs; do not describe it as a complete verified bibliography.

## Reproducibility and responsible use

- Preserve raw recordings separately from processed features.
- Do not call PWM duty a measured RPM.
- Do not claim perfectly uniform sampling.
- Do not claim calibration against a reference vibration instrument.
- Do not claim universal or industrial performance from the 100% grouped-validation result.
- Do not invent hardware connections, test outcomes, citations or benchmarks.
- Keep sensor identity and physical wiring verification limitations visible.
- Do not commit credentials or copyrighted papers without permission.

