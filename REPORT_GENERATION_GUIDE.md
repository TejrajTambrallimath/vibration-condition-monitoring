# Report Generation Guide for AI Assistants

**Project:** Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning.

This guide is written for an AI assistant or human preparing the project synopsis, final-year project report, research paper, presentation or viva notes from this repository.

## 1. Mandatory source-reading order

Before drafting, read:

1. `PROJECT_MASTER_RECORD.md`
2. `FILE_AUTHORITY_INDEX.md`
3. `AI_CONTEXT.md`
4. `REPOSITORY_STATUS.md`
5. `final_implementation/README.md`, `ARCHITECTURE.md` and `SETUP.md`
6. The actual final source code, CSV recordings, feature dataset and result files relevant to the requested chapter
7. Relevant documents under `research/`

Do not start by searching every similarly named file and choosing the newest-looking one. The authority index identifies the canonical sources.

## 2. Source-of-truth hierarchy

If sources disagree, use this order and report the conflict:

1. Actual final implementation source, final raw data and final result artefacts for implementation-specific details.
2. `PROJECT_MASTER_RECORD.md` for approved scope and consolidated facts.
3. `FILE_AUTHORITY_INDEX.md` and `REPOSITORY_STATUS.md` for classification and unresolved issues.
4. Supporting technical analysis and research documents.
5. Legacy development files only for historical context.
6. General knowledge only for clearly labelled background explanations, never to invent project-specific facts.

A file being in GitHub does not automatically make it final.

## 3. Approved project description

The project is a vibration-only experimental condition-monitoring prototype for a rotating DC motor using Raspberry Pi 4 and a GY-521 board marked MPU-6050. It distinguishes two controlled rotating-disc conditions:

- NORMAL: balanced rotating-disc arrangement.
- ABNORMAL: magnets attached to the rotating disc to introduce imbalance.

The system acquires X, Y and Z acceleration, records timestamped CSV data, divides data into non-overlapping 100-sample windows, extracts six time-domain features (per-axis RMS and peak-to-peak), compares Decision Tree, Random Forest and SVM, and uses a saved Random Forest for local inference with a 16×2 LCD/terminal output.

Do not describe the current implementation as complete vehicle diagnosis, all-fault diagnosis, future failure-time prediction, remaining-useful-life estimation or a novel ML algorithm.

## 4. Final experimental data and results

The final primary dataset is six recordings collected on 2026-11-21 at 30% PWM: three NORMAL and three ABNORMAL. Each recording has 6,000 samples (about 60 seconds), giving 36,000 raw samples. Median sample interval is about 0.01 seconds (approximately 100 Hz); actual intervals vary.

Non-overlapping windows of 100 samples produce 60 windows per recording and 360 feature windows total: 180 NORMAL and 180 ABNORMAL.

The six features, in the implemented order, are:
1. `accel_x_g_rms`
2. `accel_x_g_peak_to_peak`
3. `accel_y_g_rms`
4. `accel_y_g_peak_to_peak`
5. `accel_z_g_rms`
6. `accel_z_g_peak_to_peak`

Leave-One-Group-Out validation uses the original recording filename as the group. One complete recording is held out per fold; the other five recordings are used for training.

The reported accuracy, precision, recall and F1-score are 100% for all three models on this collected controlled dataset. The models tied. Random Forest was selected for the implemented live inference, not because it outperformed the others.

Always qualify these metrics: only six independent recordings (three per class) at one PWM setting were used. Do not imply broad real-world generalisation.

## 5. Model configurations

- Decision Tree: `max_depth=4`, `random_state=42`.
- Random Forest: 100 trees, `max_depth=5`, `class_weight="balanced"`, `random_state=42`.
- SVM: RBF kernel, `class_weight="balanced"`, with a StandardScaler pipeline.

The Random Forest was refitted using all 360 final feature windows and saved as `final_vibration_condition_rf.pkl` for deployment.

## 6. Hardware facts and cautions

Approved hardware record:
- Raspberry Pi 4.
- GY-521 board marked MPU-6050.
- SSF RS-775-12V DC motor.
- L298N motor driver.
- 16×2 LCD, direct GPIO 4-bit interface.
- Separate 12.0 V, 2.0 A motor supply and 5.1 V, 3.0 A Raspberry Pi supply.
- microSD storage and rotating disc with magnet-induced imbalance.

GPIO assignments are documented in the Project Master Record and derived from source-code configuration. They are not independent proof of physical wiring. The sensor PCB marking does not independently establish silicon identity. Do not invent unverified power, ground or LCD backlight connections.

Motor RPM was not measured. PWM duty is not RPM. No reference-instrument vibration calibration is documented.

## 7. Research and citations

Use `research/` for the base paper, IEEE comparisons and literature review. Verify exact authors, title, venue, year, DOI and the claims attributed to each paper against the original publication.

The current literature review compares six sufficiently verified papers. The historical locked 18-paper list has not yet been completely reconciled. Do not claim that all 18 references are verified or final.

Clearly distinguish:
- Primary base paper (Elsevier, not IEEE).
- IEEE journal articles.
- IEEE conference papers.
- Supporting papers that are only partially relevant.

Do not present a method from a paper as implemented unless final code/data prove it.

## 8. Legacy files

Any earlier root-level scripts, datasets, result tables or model files outside `final_implementation/` are development history unless the File Authority Index explicitly says otherwise.

Do not:
- combine old datasets with the six final recordings;
- substitute old metrics for final grouped-validation results;
- describe earlier sensor combinations as current hardware;
- use old project titles or broad vehicle-health claims;
- select a script just because its name looks similar.

If legacy material seems to contradict the final record, flag it and ask for verification.

## 9. Figures and photographs

Use only approved figures in `final_implementation/diagrams/` and real photographs in `final_implementation/hardware_photos/`. Use the circuit diagram only after checking it against actual physical wiring.

Do not use AI-generated hardware imagery as evidence that the physical prototype was assembled. Label generated conceptual illustrations as illustrative if used.

## 10. Required report discipline

- Preserve the approved title and vibration-only scope.
- Explain methods at a level supported by the actual code and experiment.
- Keep measured results separate from interpretation.
- Include limitations and future work honestly.
- Do not invent citations, equations, sample counts, hardware, measurements or tests.
- Where information is missing, write "not recorded", "not verified" or ask the user rather than guessing.
- Follow the college report template supplied by the user, but do not treat that template as evidence of implementation.

## 11. Final pre-submission checklist

- [ ] Project title and scope match the Project Master Record.
- [ ] Hardware details and pin assignments are not overstated as physically verified.
- [ ] Six final recordings and 360-window feature dataset are used.
- [ ] Feature order matches the final implementation.
- [ ] Validation is recording-wise Leave-One-Group-Out, not random splitting.
- [ ] All three models' tied metrics are reported accurately and qualified.
- [ ] Random Forest selection is explained without claiming superior accuracy.
- [ ] Research references have verified metadata and original-source citations.
- [ ] Genuine hardware photographs and verified diagrams are used.
- [ ] Limitations and unverified items are disclosed.
