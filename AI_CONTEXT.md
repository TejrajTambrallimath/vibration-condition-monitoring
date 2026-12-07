# AI Context Guide

Use this repository as the project source when preparing a synopsis, final-year report, research paper, literature review, presentation or viva material.

## Mandatory reading order
1. `PROJECT_MASTER_RECORD.md` — authoritative approved scope and verified implementation facts.
2. `FILE_AUTHORITY_INDEX.md` — identifies FINAL, AUTHORITATIVE, SUPPORTING, LEGACY and UNVERIFIED files.
3. `REPORT_GENERATION_GUIDE.md` — exact instructions for producing academic documents from this repository.
4. `REPOSITORY_STATUS.md` — unresolved checks and audit status.
5. Relevant source code, raw CSV recordings, feature/result files and research records.

## Source-of-truth rules
- The canonical final November 2026 implementation is `final_implementation/`.
- Root-level project records are authoritative for scope and consolidated facts.
- Earlier scripts, datasets, model and result folders outside `final_implementation/` are LEGACY unless the File Authority Index explicitly reclassifies them.
- Do not treat every file in the repository as final merely because it exists.
- If sources conflict, report the conflict. Do not silently reconcile it.
- Research papers support literature review; they do not prove that a method was implemented in this project.
- College templates guide formatting only and are not implementation evidence.

## Approved project scope
This is a vibration-only experimental condition-monitoring prototype for a rotating DC motor. NORMAL is a balanced rotating-disc arrangement; ABNORMAL is a disc with magnets attached to introduce imbalance. A Raspberry Pi 4 reads three-axis acceleration from a GY-521 board marked MPU-6050, records CSV data, extracts six time-domain features from non-overlapping 100-sample windows, compares Decision Tree, Random Forest and SVM, and uses a saved Random Forest for local inference and 16×2 LCD/terminal output.

Do not describe it as complete vehicle diagnosis, comprehensive machinery fault diagnosis, future failure-time prediction, remaining-useful-life estimation or a novel ML algorithm.

## Final data and evaluation
The final November 21, 2026 dataset comprises six recordings at 30% PWM: three NORMAL and three ABNORMAL, 6,000 samples per recording, 36,000 raw samples total. Median sample interval is approximately 0.01 seconds; intervals vary. The 100-sample non-overlapping windowing produces 360 feature windows, 180 per class.

Leave-One-Group-Out validation groups by original recording filename and holds out one entire recording per fold. The reported accuracy, precision, recall and F1-score are 100% for all three models on this small controlled dataset. The models tied. Random Forest was selected for live inference, not because it outperformed the others. Always qualify the result and disclose the small number of independent recordings and single PWM setting.

## Important unverified items
- GY-521 board marking is not independent proof of MPU-6050 silicon identity; an earlier WHO_AM_I note conflicts and the final reader does not read WHO_AM_I.
- GPIO assignments are derived from source-code configuration and do not independently verify physical wiring.
- The saved model artifact exists, but target-Raspberry-Pi loading and exact package-version compatibility remain to be recorded.
- Hardware photographs and complete physical wiring evidence are pending user upload/verification.
- The recovered 18-paper selection is not yet a fully reconciled verified bibliography.

For full report rules, follow `REPORT_GENERATION_GUIDE.md`. For per-file status, follow `FILE_AUTHORITY_INDEX.md`.
