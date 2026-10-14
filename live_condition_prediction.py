
import time
import joblib
import numpy as np
import pandas as pd
import os
import sys

from mpu6050.reader import read_acceleration
from lcd import lcd_init, lcd_clear, lcd_write, GPIO

# ---------------- CONFIGURATION ----------------

MODEL_FILE = "ml_model/vibration_condition_model.pkl"

WINDOW_SIZE = 100
READ_DELAY = 0.01

# ---------------- LOAD MODEL -------------------

bundle = joblib.load(MODEL_FILE)
model = bundle["model"]
features = bundle["features"]

print("\n=== LIVE VIBRATION CONDITION MONITOR ===")
print("Model loaded successfully.")
print("Keep the sensor firmly attached.")
print("Press Ctrl+C to stop.\n")

lcd_started = False

# ---------------- FEATURE EXTRACTION ------------

def extract_features(samples):
    data = pd.DataFrame(samples, columns=["x", "y", "z"])
    result = {}

    for axis in ["x", "y", "z"]:
        values = data[axis].to_numpy(dtype=float)

        # Match training and independent-test preprocessing.
        centered_values = values - np.mean(values)

        result[f"accel_{axis}_g_rms"] = np.sqrt(
            np.mean(centered_values ** 2)
        )

        result[f"accel_{axis}_g_peak_to_peak"] = (
            np.max(values) - np.min(values)
        )

    return pd.DataFrame(
        [[result[name] for name in features]],
        columns=features
    )

# ---------------- LIVE MONITORING ----------------

try:
    lcd_init()
    lcd_started = True

    lcd_clear()
    lcd_write("Vibration Monitor", 1)
    lcd_write("Starting ML...", 2)

    time.sleep(1)

    while True:
        samples = []

        for _ in range(WINDOW_SIZE):
            x, y, z = read_acceleration()
            samples.append([x, y, z])
            time.sleep(READ_DELAY)

        X_live = extract_features(samples)
        prediction = str(model.predict(X_live)[0])

        x_rms = X_live.iloc[0]["accel_x_g_rms"]
        y_rms = X_live.iloc[0]["accel_y_g_rms"]
        z_rms = X_live.iloc[0]["accel_z_g_rms"]

        print(
            f"Condition: {prediction} | "
            f"X RMS: {x_rms:.4f} | "
            f"Y RMS: {y_rms:.4f} | "
            f"Z RMS: {z_rms:.4f}",
            flush=True
        )

        lcd_clear()
        lcd_write("Vibration Status", 1)

        # Keep each LCD line within 16 characters.
        if prediction.upper() == "ABNORMAL":
            lcd_write("ABNORMAL", 2)
        else:
            lcd_write("NORMAL", 2)

except KeyboardInterrupt:
    print("\nLive monitoring stopped.")

except Exception as error:
    print(f"\nError: {error}")
    if lcd_started:
        try:
            lcd_clear()
            lcd_write("Monitor Error", 1)
            lcd_write("Check terminal", 2)
        except Exception:
            pass

finally:
    if lcd_started:
        try:
            lcd_clear()
        except Exception:
            pass

    GPIO.cleanup()
    print("GPIO cleanup completed.")

