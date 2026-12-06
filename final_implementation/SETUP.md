# Setup and Execution Guide

## 1. Project Overview

This project implements vibration-based condition monitoring of rotating machinery using Raspberry Pi 4, a GY-521 MPU-6050 accelerometer and machine learning.

The prototype classifies the rotating machine condition as NORMAL or ABNORMAL.

## 2. Hardware Requirements

- Raspberry Pi 4
- GY-521 MPU-6050 accelerometer module
- SSF RS-775-12V DC motor
- L298N motor driver
- Rotating disc with balanced and unbalanced arrangements
- 16×2 LCD
- Appropriate power supplies

## 3. Software Requirements

- Raspberry Pi OS
- Python 3
- NumPy
- Pandas
- Scikit-learn
- Joblib
- Raspberry Pi GPIO library
- SMBus/I2C support

Refer to `requirements.txt` for the Python package dependencies.

## 4. Raspberry Pi Configuration

1. Enable the I2C interface on Raspberry Pi.
2. Connect the MPU-6050 module using the I2C interface.
3. Install the required Python packages.
4. Ensure the Raspberry Pi GPIO and SMBus libraries are available.

The exact operating-system and Python versions should be recorded when preparing a reproducible installation.

## 5. Feature Extraction

Run `extract_final_features.py` to process the six final vibration recordings.

The script divides the recordings into windows of 100 samples and extracts RMS and peak-to-peak features for all three axes.

The output is stored in:

`results/final_vibration_features.csv`

## 6. Model Training and Evaluation

Run `train_final_models.py` to compare:

- Decision Tree
- Random Forest
- Support Vector Machine

The evaluation uses recording-wise Leave-One-Group-Out validation.

Run `save_final_rf_model.py` to save the final Random Forest model.

## 7. Live Monitoring

Run `live_vibration_monitor_final.py` on the Raspberry Pi after configuring the sensor, LCD and motor-control hardware.

The program acquires vibration samples, extracts the six statistical features and predicts the machine condition using the saved Random Forest model.

The result is displayed on the LCD and terminal.

## 8. Important Notes

- The final experimental dataset contains six recordings collected at 30% PWM.
- NORMAL represents the balanced rotating-disc condition.
- ABNORMAL represents the deliberately unbalanced rotating-disc condition.
- The reported evaluation results apply to the controlled experimental dataset.
- The saved model may depend on the Scikit-learn version used during training. Record and verify software versions before reproducing the experiment.
- Check hardware connections and motor safety before running the prototype.
