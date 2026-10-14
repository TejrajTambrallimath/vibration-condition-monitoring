import os
import numpy as np
import pandas as pd

DATA_DIR = "data"
OUTPUT_FILE = os.path.join(DATA_DIR, "vibration_features.csv")

RECORDINGS = {
    "NORMAL": [
        "normal_clean.csv",
        "normal_run2.csv",
        "normal_run3.csv",
    ],
    "ABNORMAL": [
        "abnormal_run1.csv",
        "abnormal_run2.csv",
        "abnormal_run3.csv",
    ],
}

WINDOW_SIZE = 100

def extract_window_features(window):
    features = {}

    for axis in ["accel_x_g", "accel_y_g", "accel_z_g"]:
        values = window[axis].to_numpy(dtype=float)

        # Remove the mean to focus on vibration variation
        values = values - np.mean(values)

        features[f"{axis}_rms"] = np.sqrt(np.mean(values ** 2))
        features[f"{axis}_std"] = np.std(values)
        features[f"{axis}_peak_to_peak"] = np.ptp(values)

    return features


all_features = []

for condition, filenames in RECORDINGS.items():
    for filename in filenames:
        filepath = os.path.join(DATA_DIR, filename)

        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Missing recording: {filepath}")

        data = pd.read_csv(filepath)

        if data.empty:
            raise ValueError(f"Empty recording: {filepath}")

        print(f"Processing {filename}: {len(data)} samples")

        # Non-overlapping windows; discard any incomplete final window
        for start in range(0, len(data) - WINDOW_SIZE + 1, WINDOW_SIZE):
            window = data.iloc[start:start + WINDOW_SIZE]

            row = extract_window_features(window)
            row["condition"] = condition
            row["recording"] = filename
            all_features.append(row)

features_df = pd.DataFrame(all_features)

if features_df.empty:
    raise ValueError("No features extracted. Check the input recordings.")

os.makedirs(DATA_DIR, exist_ok=True)
features_df.to_csv(OUTPUT_FILE, index=False)

print("\nFeature extraction completed!")
print("Total windows:", len(features_df))
print("\nWindows per condition:")
print(features_df["condition"].value_counts())
print("\nSaved to:", OUTPUT_FILE)
print("\nFirst five rows:")
print(features_df.head())
