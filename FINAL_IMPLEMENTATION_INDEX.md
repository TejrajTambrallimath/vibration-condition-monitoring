# Final Implementation File Index

This index identifies the final implementation files located in the project audit archive. It is a transfer checklist, not a claim that all files have already been committed to this GitHub repository.

## Approved final code files in the audit archive

| Role | Archive path | Purpose |
|---|---|---|
| Feature extraction | `vibration/extract_final_features.py` | Builds six statistical features from the six final recordings |
| Model comparison | `vibration/train_final_models.py` | Compares Decision Tree, Random Forest and SVM using Leave-One-Group-Out by recording |
| Final model export | `vibration/save_final_rf_model.py` | Fits and saves the final Random Forest bundle |
| Live monitor | `vibration/live_vibration_monitor_final.py` | Samples on Raspberry Pi, computes six features, predicts and updates LCD |
| Sensor reader | `vibration/mpu6050/reader.py` | I²C accelerometer setup and three-axis acquisition |
| LCD driver | `vibration/lcd.py` | Direct GPIO 4-bit 16×2 LCD driver |

## Final training recordings

The archive contains these six 30%-PWM recordings, each with 6,000 data rows plus a header:

**NORMAL**
- `vibration/recordings/NORMAL_30PWM_20261121_011412.csv`
- `vibration/recordings/NORMAL_30PWM_20261121_011842.csv`
- `vibration/recordings/NORMAL_30PWM_20261121_012144.csv`

**ABNORMAL**
- `vibration/recordings/ABNORMAL_30PWM_20261121_013804.csv`
- `vibration/recordings/ABNORMAL_30PWM_20261121_014105.csv`
- `vibration/recordings/ABNORMAL_30PWM_20261121_014351.csv`

## Final result artefacts in the archive

- `vibration/results/final_vibration_features.csv`
- `vibration/results/final_model_results/model_comparison.csv`
- Per-model prediction CSVs and confusion-matrix CSVs in `vibration/results/final_model_results/`
- `vibration/ml_model/final_vibration_condition_rf.pkl`

## Important transfer status

The archive has been inspected and these paths have been identified. The exact contents have not yet been transferred into this GitHub repository by this index commit. Do not treat a file as uploaded merely because its path appears here.

The model `.pkl` is a binary file. It should be uploaded through a binary-safe Git workflow or Git LFS, not converted into text. Before committing, verify the model bundle matches the six feature names and the final feature dataset.

## Reproducibility checks before release

1. Run feature extraction from the six raw recordings and compare the generated feature CSV with the archived final feature CSV.
2. Re-run grouped model evaluation and compare its metrics with the archived comparison CSV.
3. Confirm the final model bundle feature order and class labels.
4. Confirm live inference uses the same preprocessing and feature order as training.
5. Record dependency versions and Raspberry Pi OS/Python versions if available.
6. Keep the October independent-test results separate from the November grouped-validation results.
