# Repository Status and Final Audit

**Audit date:** 2026-12-07  
**Audit scope:** Project facts, final implementation/code, dataset/results, research literature, research gap and repository structure.

## Overall assessment

The repository now contains a clearly separated `final_implementation/` folder with the six final November 2026 recordings, final feature table, result CSVs, final model artifact and live Raspberry Pi implementation files. Earlier development files remain at the repository root and under the earlier `data/`, `results/` and `ml_model/` folders. They must continue to be labelled as earlier iterations and must not be confused with the final November workflow.

The approved `PROJECT_MASTER_RECORD.md` remains the source of truth. `PROJECT_TECHNICAL_ANALYSIS.md` and `research/LITERATURE_REVIEW.md` provide the detailed technical and literature analyses.

## 1. Project facts and technical accuracy

**Status: Mostly consistent; two items require confirmation.**

- Project scope is correctly limited to a controlled rotating DC motor experiment: balanced disc versus magnet-induced imbalance.
- The final workflow uses Raspberry Pi 4, GY-521 board marked MPU-6050, six time-domain features and local Random Forest inference.
- The final dataset is six 30%-PWM recordings, 36,000 raw samples and 360 non-overlapping feature windows.
- The 100% metrics are correctly described as preliminary results on the six-recording controlled dataset. All three classifiers tie; Random Forest is the deployed model, not the most accurate model.
- **Sensor identity confirmation required:** the master record says board marked MPU-6050, while an earlier note reports WHO_AM_I=0x70. The current final reader does not read WHO_AM_I. Do not claim confirmed MPU-6050 silicon until this is resolved.
- **Physical wiring confirmation required:** GPIO assignments are extracted from code and have not been independently checked against the physical wiring.

## 2. Final implementation and code

**Status: Final files present; one reproducibility fix applied.**

The final folder contains:
- `extract_final_features.py`
- `train_final_models.py`
- `save_final_rf_model.py`
- `live_vibration_monitor_final.py`
- `mpu6050/reader.py`
- `lcd.py`
- motor-control modules
- the final model artifact and supporting READMEs

**Fix applied:** `train_final_models.py` originally wrote result files into `results/final_model_results/`, while the committed final result artefacts and setup guide use `results/`. The script now writes to `results/` so the documented outputs and generated outputs align.

**Remaining verification:** the saved model binary is present, but its internal bundle and runtime compatibility still need to be confirmed by loading it on the target Raspberry Pi with the recorded software versions. The final live script does not itself start the motor; motor control is separate.

## 3. Dataset and experimental results

**Status: Files present; result claims properly scoped.**

The final folder contains the six named November recordings, `final_vibration_features.csv`, model comparison, per-model prediction files and confusion matrices. The reported result is 100% for accuracy, ABNORMAL precision, recall and F1 for Decision Tree, Random Forest and SVM.

Do not merge the earlier October independent-test experiment or other 50%/70%/90% PWM observations into the six-recording final grouped-validation result. The final model comparison must remain tied to the six 30%-PWM recordings.

## 4. Research papers and literature review

**Status: Literature review added; the original 18-paper bibliography is not yet fully reconciled.**

`research/LITERATURE_REVIEW.md` now compares six papers for which sufficient title/metadata and topical evidence are available, including the Elsevier base paper, the 2024 IEEE conference paper, the 2025 IEEE TIM paper and three additional IEEE references.

The project history records a locked 18-paper IEEE selection, but recovered records contain inconsistent numbering/title details and incomplete bibliographic metadata for some entries. The list has not been silently replaced. Before manuscript submission, reconcile all 18 original entries against the saved IEEE Xplore records/PDFs and complete authors, venue, year, DOI and methods/results for each.

## 5. Research gap and contribution

**Status: Consistent with implementation.**

The gap is framed as an implementation-oriented, controlled prototype, not a novel algorithm or first-of-its-kind architecture. The contribution is limited to three-axis acquisition, balanced/imbalanced disc experiment, six interpretable time-domain features, recording-wise model comparison and local Raspberry Pi inference.

## 6. Repository structure and documentation

**Status: Good separation; some final checks remain.**

- Root README points to the authoritative master record and explains that earlier development files exist.
- `final_implementation/` separates the final November workflow.
- `PROJECT_FACTS.md`, `PROJECT_TECHNICAL_ANALYSIS.md` and `EVIDENCE_INDEX.md` provide project facts and claim-to-evidence guidance.
- `research/` contains the base-paper analysis, two IEEE comparison records, research-gap note and literature review.
- College report/PPT templates are intentionally not stored as project knowledge-base content.

## Keep / Fix / Confirm

### Keep
- Approved project title and controlled two-condition scope.
- Six-feature time-domain pipeline and recording-wise validation.
- Earlier development data/code retained but clearly distinguished.
- Conservative reporting of 100% results and limitations.
- Research gap framed as practical implementation, not algorithmic novelty.

### Fixes applied in this audit
- Added `PROJECT_TECHNICAL_ANALYSIS.md`.
- Added `research/LITERATURE_REVIEW.md`.
- Corrected final model-training result output path to `final_implementation/results/`.
- Rewrote setup instructions to distinguish OS hardware dependencies from Python requirements and to use the correct working directory.
- Replaced this stale status document with the current audit findings.

### Confirm before final academic submission
1. Read and record the sensor WHO_AM_I value; reconcile MPU-6050 versus MPU-6500 identity.
2. Verify physical GPIO wiring against the source-code BCM assignments and photograph the final setup.
3. Load the saved model on the actual Raspberry Pi and record Python/scikit-learn/joblib versions.
4. Reconcile the original locked 18 IEEE papers and complete all bibliography metadata and paper-by-paper comparison.
5. Inspect the final hardware photographs/circuit diagram and check for unsafe or unsupported claims.
6. If new experiments are conducted, preserve raw data and rerun recording-wise evaluation; do not overwrite the approved final dataset without change control.

## Final audit conclusion

The repository is now well-organized enough to support technical analysis and continued research-paper preparation. It is **not yet a fully publication-verified archive** because sensor silicon identity, on-device model loading/version compatibility, physical wiring evidence and the complete original 18-paper bibliography remain to be confirmed. No new hardware features or scope changes are recommended as part of this audit.
