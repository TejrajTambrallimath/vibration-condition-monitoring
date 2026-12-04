# Repository Status and Evidence Notes

**Reviewed:** 2026-12-04

## Important distinction

This repository contains earlier development iterations as well as project code and data. The approved final project record describes a later November 2026 workflow: six 30%-PWM recordings, three NORMAL and three ABNORMAL; 36,000 raw samples; 360 six-feature windows; recording-wise Leave-One-Group-Out validation; and a saved Random Forest for local inference.

The files currently visible in GitHub do not yet fully match that approved final workflow. Keep this discrepancy visible until the exact final scripts, model and dataset are uploaded and checked.

## Audit findings from current repository files

### Feature extraction mismatch
The current root-level `extract_features.py`:
- Reads `normal_clean.csv`, `normal_run2.csv`, `normal_run3.csv` and three earlier ABNORMAL recordings.
- Computes nine features per window: RMS, standard deviation and peak-to-peak for each of X, Y and Z.
- Writes `data/vibration_features.csv`.

The approved final workflow uses six recordings dated 2026-11-21 and six features (RMS and peak-to-peak for each axis). Therefore, this root-level script is an earlier development version unless separately updated and verified.

### Training and model-save files
The current `train_condition_models.py` and `save_condition_model.py` read `data/vibration_features_clean.csv`, not the final November feature dataset name documented in the master record. They use the six RMS/peak-to-peak features and recording-group Leave-One-Group-Out validation. The training script's model definitions match the recorded Decision Tree, Random Forest and SVM settings, but the exact training input file and model binary must be reconciled against the final November workflow before calling this repository snapshot fully reproducible.

### Live inference
The current `live_condition_prediction.py` loads `ml_model/vibration_condition_model.pkl`, takes 100 readings with a 0.01-second sleep, extracts six features and displays a prediction on the LCD. It does not visibly implement the later monotonic-clock scheduling and observed-rate reporting described in the approved final workflow. Treat it as an earlier live-inference version until compared with the final project source.

### Earlier independent-test result
The repository includes two October 2026 independent-test recordings and `evaluate_independent_test.py`. The existing `results/live_test_summary.txt` reports 118 independent-test windows and 100% observed accuracy. Keep this as a separate earlier experiment. Do not merge its 118 windows with the final November grouped-validation dataset or describe it as the same evaluation.

### Result CSV
The current `results/model_comparison.csv` reports 100% accuracy, precision, recall and F1 for Decision Tree, Random Forest and SVM. The values agree with the approved final summary, but the repository's current training input path must be reconciled before asserting that this CSV was regenerated from the six final November recordings.

## Current repository contents observed
- Python sensor acquisition, motor control, LCD, feature extraction, training, live prediction and evaluation scripts.
- Raw and processed CSV files under `data/`.
- A serialized model under `ml_model/`.
- Evaluation/live-prediction artefacts under `results/` and `report/results/`.
- Requirements and Git ignore configuration.

## Audit tasks before calling repository complete
- [ ] Add the final six November recordings if permitted and not already present.
- [ ] Add the exact final feature extraction, model training/saving and live inference scripts from the audited final project source.
- [ ] Verify the model bundle corresponds to the final six-feature Random Forest.
- [ ] Link each reported metric to its exact result output.
- [ ] Label earlier experiments as development/previous experiments; do not silently delete them.
- [ ] Add prototype photographs with captions after checking for personal information.
- [ ] Add a verified bibliography and DOI links.
- [ ] Check for credentials, private data and large binaries before committing.

## Evidence policy
If a file cannot be inspected or does not support a claim, mark it unverified. Do not infer contents from filenames.
