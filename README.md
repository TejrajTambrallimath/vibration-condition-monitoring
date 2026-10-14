# Vibration-Based Condition Monitoring

A Raspberry Pi 4 and MPU6050-based vibration monitoring
prototype using machine learning.

## Hardware
- Raspberry Pi 4
- MPU6050 accelerometer
- 12V DC motor and L298N driver
- Rotating disc with controlled imbalance
- LCD display

## Software
- Python 3
- NumPy, Pandas, scikit-learn
- joblib and Matplotlib

## Method
1. Collect three-axis vibration data.
2. Extract RMS and peak-to-peak features.
3. Compare Decision Tree, Random Forest and SVM.
4. Use Random Forest for live NORMAL/ABNORMAL classification.

## Test Results
118 windows from two additional recordings were
classified correctly (100% observed accuracy).

This is a preliminary result from one motor setup.
It does not prove generalization to other machines
or predict future failures.

## Main Files
- main.py
- live_condition_prediction.py
- extract_features.py
- train_condition_models.py
- save_condition_model.py
- evaluate_independent_test.py
- create_results_graphs.py

See data/ and results/ for dataset information
and evaluation outputs.
