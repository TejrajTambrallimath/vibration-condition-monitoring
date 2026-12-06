# Setup and Execution Guide

## 1. Scope

This folder contains the final documented Raspberry Pi vibration-monitoring workflow. Run the commands below from the `final_implementation/` directory because the scripts use relative paths.

## 2. Hardware

- Raspberry Pi 4
- GY-521 accelerometer board marked MPU-6050
- SSF RS-775-12V DC motor
- L298N motor driver
- Rotating disc with balanced and magnet-induced imbalanced arrangements
- 16×2 LCD
- Separate motor and Raspberry Pi power supplies

Check the approved `../PROJECT_MASTER_RECORD.md` for the GPIO assignments and supply details. Those pin assignments come from source code and are not a substitute for checking the physical wiring. Secure the rotating disc and magnets before operating the motor.

## 3. Raspberry Pi system dependencies

Enable I²C using Raspberry Pi configuration. Install the OS-level GPIO and SMBus packages:

```bash
sudo apt update
sudo apt install -y python3-smbus python3-rpi.gpio python3-venv
```

Create an environment that can access the Raspberry Pi's OS-provided hardware modules:

```bash
cd final_implementation
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The Python requirements file covers NumPy, pandas, scikit-learn and joblib. The `smbus` and `RPi.GPIO` imports are supplied by Raspberry Pi OS packages above.

Record the actual Raspberry Pi OS, Python, NumPy, pandas, scikit-learn and joblib versions used for a reproducible run. The model is a joblib/pickle artifact and package-version compatibility should be checked on the target Pi.

## 4. Final data and feature extraction

The six final 30%-PWM recordings are stored in `recordings/`. Run:

```bash
python extract_final_features.py
```

This creates `results/final_vibration_features.csv`. It divides each recording into non-overlapping 100-sample windows and calculates six time-domain features: X/Y/Z RMS and peak-to-peak.

## 5. Model comparison

Run:

```bash
python train_final_models.py
```

This compares Decision Tree, Random Forest and RBF-SVM using Leave-One-Group-Out validation, with recording filename as the group. The script writes its comparison, per-model predictions and confusion matrices directly to `results/`.

The committed `results/model_comparison.csv` is the reported comparison artifact. Re-running the script will replace the corresponding generated result files and the measured evaluation-time values may differ.

## 6. Save the deployed Random Forest

Run:

```bash
python save_final_rf_model.py
```

This refits the configured Random Forest on all final feature windows and saves `ml_model/final_vibration_condition_rf.pkl`. This full-data fit is for deployment; it is not a separate test result.

## 7. Live monitoring

After checking the sensor, LCD and motor wiring, start the motor using the separately verified motor-control procedure, then run:

```bash
python live_vibration_monitor_final.py
```

The live script acquires 100 samples per window, calculates the same six features, loads the saved model and displays NORMAL/ABNORMAL on the terminal and LCD. Its 100 Hz value is a sampling target; observed intervals can vary.

Stop the monitor with Ctrl+C. Confirm that the motor is stopped safely using the project's motor-control procedure.

## 8. Important interpretation limits

- The final evaluation uses six recordings: three NORMAL and three ABNORMAL, collected at 30% PWM.
- NORMAL is the balanced disc; ABNORMAL is the magnet-induced imbalanced disc.
- The reported 100% metrics apply only to this small controlled dataset.
- RPM was not measured; PWM duty is not RPM.
- No reference vibration-instrument calibration, systematic multi-speed test, inference-latency benchmark or long-duration uptime test is documented.
- The sensor PCB marking is recorded as GY-521/MPU-6050; silicon identity has not been independently verified.
