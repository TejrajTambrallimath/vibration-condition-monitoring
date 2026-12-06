# System Architecture and Working Flow

## 1. System Overview

The proposed system monitors the vibration behaviour of a rotating DC motor using a three-axis accelerometer, Raspberry Pi 4 and machine learning.

The system distinguishes between two experimental conditions:

- NORMAL: Balanced rotating-disc arrangement.
- ABNORMAL: Deliberately unbalanced rotating-disc arrangement.

## 2. Hardware Architecture

The hardware consists of:

1. SSF RS-775-12V DC motor — provides the rotating mechanical system.
2. Rotating disc — configured in balanced and unbalanced conditions.
3. GY-521 MPU-6050 accelerometer module — acquires three-axis acceleration readings.
4. Raspberry Pi 4 — performs data acquisition, processing and machine learning inference.
5. L298N motor driver — controls the DC motor.
6. 16×2 LCD — displays the predicted machine condition.

## 3. Software Architecture

The software pipeline consists of the following stages:

### Stage 1 — Vibration Data Acquisition
The accelerometer measures vibration along the X, Y and Z axes. The Raspberry Pi reads the sensor through I2C.

### Stage 2 — Data Recording
The acquired readings are stored in timestamped CSV files for subsequent processing and analysis.

### Stage 3 — Feature Extraction
The vibration recordings are divided into windows of 100 samples.

Six statistical features are calculated:
- X-axis RMS
- X-axis peak-to-peak
- Y-axis RMS
- Y-axis peak-to-peak
- Z-axis RMS
- Z-axis peak-to-peak

### Stage 4 — Model Training and Evaluation
Three machine learning algorithms are compared:
- Decision Tree
- Random Forest
- Support Vector Machine

Recording-wise Leave-One-Group-Out validation is used for model evaluation.

### Stage 5 — Model Saving
The Random Forest model is trained using the complete final feature dataset and saved as a Pickle file.

### Stage 6 — Live Condition Monitoring
The Raspberry Pi acquires vibration samples, extracts the same six features and uses the saved Random Forest model to predict the condition.

### Stage 7 — Output Display
The predicted condition is displayed on the LCD and terminal as NORMAL or ABNORMAL.

## 4. Overall Working Flow

Motor rotation
→ Vibration generation
→ MPU-6050 accelerometer
→ Raspberry Pi 4
→ Vibration data acquisition
→ Windowing and feature extraction
→ Machine learning model
→ Condition classification
→ LCD and terminal output

## 5. Experimental Conditions

The prototype uses a controlled rotating-disc experiment.

- NORMAL condition: balanced disc arrangement.
- ABNORMAL condition: magnets attached to the disc to introduce imbalance.

The final primary dataset was collected at 30% PWM and contains three recordings for each condition.

## 6. System Scope

The implementation demonstrates vibration-based condition classification for the experimental rotating motor setup. It does not estimate remaining useful life or predict the time of future machine failure.
