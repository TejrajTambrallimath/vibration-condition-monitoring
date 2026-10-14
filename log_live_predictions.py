import csv
import os
import time
from datetime import datetime

import joblib
import numpy as np
import pandas as pd

from mpu6050.reader import read_acceleration

MODEL_FILE = "ml_model/vibration_condition_model.pkl"
OUTPUT_FILE = "results/live_predictions.csv"

WINDOW_SIZE = 100
READ_DELAY = 0.01

os.makedirs("results", exist_ok=True)

bundle = joblib.load(MODEL_FILE)
model = bundle["model"]
features = bundle["features"]

def extract_features(samples):
    data = pd.DataFrame(samples, columns=["x", "y", "z"])
    result = {}

    for axis in ["x", "y", "z"]:
        values = data[axis].to_numpy()
        result[f"accel_{axis}_g_rms"] = float(
            np.sqrt(np.mean(values ** 2))
        )
        result[f"accel_{axis}_g_peak_to_peak"] = float(
            np.max(values) - np.min(values)
        )

    return pd.DataFrame(
        [[result[name] for name in features]],
        columns=features
    )

file_exists = (
    os.path.exists(OUTPUT_FILE)
    and os.path.getsize(OUTPUT_FILE) > 0
)

print("=== LIVE PREDICTION LOGGER ===")
print("Model loaded.")
print("Predictions will be saved to:", OUTPUT_FILE)
print("Press Ctrl+C to stop.")

try:
    with open(OUTPUT_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "prediction",
                "x_rms_g",
                "y_rms_g",
                "z_rms_g"
            ])
            file.flush()

        while True:
            samples = []

            for _ in range(WINDOW_SIZE):
                x, y, z = read_acceleration()
                samples.append([x, y, z])
                time.sleep(READ_DELAY)

            X_live = extract_features(samples)
            prediction = model.predict(X_live)[0]

            x_rms = X_live.iloc[0]["accel_x_g_rms"]
            y_rms = X_live.iloc[0]["accel_y_g_rms"]
            z_rms = X_live.iloc[0]["accel_z_g_rms"]

            writer.writerow([
                datetime.now().isoformat(timespec="seconds"),
                prediction,
                round(x_rms, 4),
                round(y_rms, 4),
                round(z_rms, 4)
            ])
            file.flush()

            print(
                f"{prediction} | "
                f"X RMS: {x_rms:.4f} | "
                f"Y RMS: {y_rms:.4f} | "
                f"Z RMS: {z_rms:.4f}"
            )

except KeyboardInterrupt:
    print("\nLogging stopped. Data has been saved.")

finally:
    print("Log file:", OUTPUT_FILE)
