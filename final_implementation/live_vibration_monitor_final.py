import time
import joblib
import numpy as np
import pandas as pd

from mpu6050.reader import read_acceleration
from lcd import lcd_init, lcd_clear, lcd_write, GPIO

# ------------ CONFIGURATION ------------

MODEL_FILE = "ml_model/final_vibration_condition_rf.pkl"

WINDOW_SIZE = 100
SAMPLE_RATE = 100
SAMPLE_INTERVAL = 1.0 / SAMPLE_RATE

EXPECTED_FEATURES = [
    "accel_x_g_rms",
    "accel_x_g_peak_to_peak",
    "accel_y_g_rms",
    "accel_y_g_peak_to_peak",
    "accel_z_g_rms",
    "accel_z_g_peak_to_peak",
]

lcd_started = False

# ------------ LOAD MODEL ------------

bundle = joblib.load(MODEL_FILE)

model = bundle["model"]
features = bundle["features"]

if features != EXPECTED_FEATURES:
    raise ValueError("Model feature order does not match!")

print("\n====================================")
print(" VIBRATION CONDITION MONITOR")
print("====================================")
print("Model: Random Forest")
print("Trees:", model.n_estimators)
print("Features verified:", len(features))
print("Sampling target:", SAMPLE_RATE, "Hz")
print("Press Ctrl+C to stop.")
print("====================================")

# ------------ FEATURE EXTRACTION ------------

def extract_features(samples):

    data = np.asarray(samples, dtype=float)

    result = {}

    for index, axis in enumerate(["x", "y", "z"]):

        values = data[:, index]

        centered = values - np.mean(values)

        result[f"accel_{axis}_g_rms"] = np.sqrt(
            np.mean(centered ** 2)
        )

        result[f"accel_{axis}_g_peak_to_peak"] = (
            np.max(values) - np.min(values)
        )

    return pd.DataFrame(
        [[result[name] for name in features]],
        columns=features
    )

# ------------ LIVE MONITORING ------------

try:

    lcd_init()
    lcd_started = True

    lcd_clear()
    lcd_write("Vibration Monitor", 1)
    lcd_write("Loading model...", 2)

    time.sleep(1)

    print("\nLive monitoring started.")

    while True:

        samples = []
        sample_times = []

        next_sample = time.monotonic()

        for _ in range(WINDOW_SIZE):

            x, y, z = read_acceleration()

            samples.append([x, y, z])
            sample_times.append(time.monotonic())

            next_sample += SAMPLE_INTERVAL

            delay = next_sample - time.monotonic()

            if delay > 0:
                time.sleep(delay)

        # Actual acquisition rate
        elapsed = sample_times[-1] - sample_times[0]

        actual_rate = (
            (WINDOW_SIZE - 1) / elapsed
            if elapsed > 0 else 0
        )

        # Extract the same six training features
        X_live = extract_features(samples)

        # Random Forest prediction
        prediction = str(model.predict(X_live)[0])

        x_rms = X_live.iloc[0]["accel_x_g_rms"]
        y_rms = X_live.iloc[0]["accel_y_g_rms"]
        z_rms = X_live.iloc[0]["accel_z_g_rms"]

        print(
            f"Condition: {prediction} | "
            f"X RMS: {x_rms:.4f} | "
            f"Y RMS: {y_rms:.4f} | "
            f"Z RMS: {z_rms:.4f} | "
            f"Rate: {actual_rate:.2f} Hz",
            flush=True
        )

        # LCD output
        lcd_clear()
        lcd_write("Vibration Status", 1)

        if prediction.upper() == "ABNORMAL":
            lcd_write("ABNORMAL", 2)
        else:
            lcd_write("NORMAL", 2)

except KeyboardInterrupt:

    print("\nMonitoring stopped by user.")

except Exception as error:

    print("\nERROR:", error)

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
