# Final Implementation

## Project Title
Vibration-Based Condition Monitoring of Rotating Machinery Using Embedded Systems and Machine Learning

## 1. Hardware Used
- Raspberry Pi 4
- GY-521 MPU-6050 accelerometer module
- SSF RS-775-12V DC motor
- L298N motor driver
- Rotating disc with balanced and deliberately unbalanced conditions
- 16×2 LCD
- Motor and Raspberry Pi power supplies

## 2. Implementation
The system acquires three-axis vibration data from the accelerometer using Raspberry Pi 4. The collected samples are processed using Python.

## 3. Feature Extraction
The implementation uses 100-sample windows and extracts six statistical features:

- X-axis RMS
- X-axis peak-to-peak
- Y-axis RMS
- Y-axis peak-to-peak
- Z-axis RMS
- Z-axis peak-to-peak

## 4. Machine Learning
The following algorithms are compared:
- Decision Tree
- Random Forest
- Support Vector Machine (SVM)

The final saved Random Forest model is used for local vibration-condition prediction.

## 5. Output
The predicted machine condition is displayed on a 16×2 LCD as:
- NORMAL
- ABNORMAL

## 6. Dataset
The final evaluation dataset contains six recordings collected at 30% PWM:
- Three NORMAL recordings
- Three ABNORMAL recordings

Each recording contains approximately 60 seconds of vibration samples at a nominal sampling rate of 100 Hz.

## 7. Evaluation
The existing recording-wise Leave-One-Group-Out evaluation reports 100% accuracy for all three compared algorithms on this controlled dataset.

This result should not be interpreted as guaranteed performance on other machines, faults or operating speeds.

## 8. Important Note
This folder is reserved for the final implementation files. Earlier experiments and development versions are retained separately in the main repository.
