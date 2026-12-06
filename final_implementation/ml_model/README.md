# Final Machine Learning Model

This folder contains the trained Random Forest model used for live vibration-condition classification.

## Model File
`final_vibration_condition_rf.pkl`

## Purpose
The saved model receives six statistical features extracted from three-axis vibration data:

- X-axis RMS
- X-axis peak-to-peak
- Y-axis RMS
- Y-axis peak-to-peak
- Z-axis RMS
- Z-axis peak-to-peak

## Prediction Classes
- NORMAL
- ABNORMAL

The model is loaded by `live_vibration_monitor_final.py` for local inference on Raspberry Pi 4.
