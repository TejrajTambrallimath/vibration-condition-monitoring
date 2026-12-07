# Final Implementation Index

**Status:** Current GitHub inventory guide  
**Canonical directory:** `final_implementation/`  
**Last reviewed:** 2026-12-07

This index describes the final implementation files that are already present in this GitHub repository. It replaces the earlier transfer-checklist wording, which incorrectly implied that the files had not yet been committed.

## Final code and documentation

| Path | Purpose |
|---|---|
| `final_implementation/README.md` | Final implementation overview |
| `final_implementation/ARCHITECTURE.md` | System architecture and working flow |
| `final_implementation/SETUP.md` | Setup and reproducibility instructions |
| `final_implementation/requirements.txt` | Python package requirements |
| `final_implementation/extract_final_features.py` | Extracts six features from the six final recordings |
| `final_implementation/train_final_models.py` | Compares Decision Tree, Random Forest and SVM using Leave-One-Group-Out validation |
| `final_implementation/save_final_rf_model.py` | Fits and saves the final Random Forest model |
| `final_implementation/live_vibration_monitor_final.py` | Live Raspberry Pi inference and display |
| `final_implementation/mpu6050/reader.py` | I²C accelerometer setup and three-axis acquisition |
| `final_implementation/lcd.py` | Direct GPIO 4-bit 16×2 LCD driver |
| `final_implementation/motor/controller.py`, `motor/motor.py` | Motor-control modules |

## Final training recordings

Stored in `final_implementation/recordings/`:

**NORMAL**
- `NORMAL_30PWM_20261121_011412.csv`
- `NORMAL_30PWM_20261121_011842.csv`
- `NORMAL_30PWM_20261121_012144.csv`

**ABNORMAL**
- `ABNORMAL_30PWM_20261121_013804.csv`
- `ABNORMAL_30PWM_20261121_014105.csv`
- `ABNORMAL_30PWM_20261121_014351.csv`

Each recording contains 6,000 samples. Total: 36,000 raw samples.

## Final result artefacts

Stored in `final_implementation/results/`:
- `final_vibration_features.csv`
- `model_comparison.csv`
- Per-model prediction CSVs
- Confusion-matrix CSVs

The final feature dataset contains 360 windows, six features per window, 180 NORMAL and 180 ABNORMAL.

## Saved model

Stored in `final_implementation/ml_model/final_vibration_condition_rf.pkl`.

The binary model artifact is present in the repository. Loading and compatibility on the actual Raspberry Pi with recorded software versions remains a verification task.

## Figures and photographs

- `final_implementation/diagrams/` — approved technical diagram assets should be uploaded here; see its README.
- `final_implementation/hardware_photos/` — genuine photographs of the assembled prototype; awaiting user uploads.
- `final_implementation/circuit_diagrams/` — final hardware connection diagram and editable source; physical wiring verification remains pending.

## Validation and scope reminders

- The six final recordings are from 2026-11-21 at 30% PWM.
- Window size is 100 samples, non-overlapping.
- Validation is Leave-One-Group-Out by original recording filename.
- All three compared models tied at 100% on this controlled dataset.
- Random Forest was selected for live inference, not because it outperformed the other models.
- The results do not establish generalisation to other machines, operating speeds, fault types or industrial settings.

## Legacy files

Earlier root-level scripts, datasets, result tables and model artifacts outside `final_implementation/` are development history unless the [File Authority Index](FILE_AUTHORITY_INDEX.md) explicitly reclassifies them. Do not substitute them for the canonical final files.
