
import os
import numpy as np
import pandas as pd

RECORDINGS_DIR = "recordings"
OUTPUT_FILE = "results/final_vibration_features.csv"

RECORDINGS = {
    "NORMAL": [
        "NORMAL_30PWM_20261121_011412.csv",
        "NORMAL_30PWM_20261121_011842.csv",
        "NORMAL_30PWM_20261121_012144.csv",
    ],
    "ABNORMAL": [
        "ABNORMAL_30PWM_20261121_013804.csv",
        "ABNORMAL_30PWM_20261121_014105.csv",
        "ABNORMAL_30PWM_20261121_014351.csv",
    ],
}

WINDOW_SIZE = 100
AXES = ["accel_x_g", "accel_y_g", "accel_z_g"]


def extract_window_features(window):
    features = {}

    for axis in AXES:
        values = window[axis].to_numpy(dtype=float)

        # Remove gravity and sensor bias
        values = values - np.mean(values)

        features[f"{axis}_rms"] = np.sqrt(
            np.mean(values ** 2)
        )

        features[f"{axis}_peak_to_peak"] = np.ptp(values)

    return features


def main():
    all_features = []

    for condition, filenames in RECORDINGS.items():
        for filename in filenames:
            filepath = os.path.join(RECORDINGS_DIR, filename)

            if not os.path.exists(filepath):
                raise FileNotFoundError(filepath)

            data = pd.read_csv(filepath)

            if not set(AXES).issubset(data.columns):
                raise ValueError(f"Missing acceleration columns: {filename}")

            if data[AXES].isnull().any().any():
                raise ValueError(f"Missing sensor values: {filename}")

            print(f"Processing {filename}: {len(data)} samples")

            for start in range(
                0, len(data) - WINDOW_SIZE + 1, WINDOW_SIZE
            ):
                window = data.iloc[start:start + WINDOW_SIZE]

                row = extract_window_features(window)
                row["condition"] = condition
                row["recording"] = filename

                all_features.append(row)

    features_df = pd.DataFrame(all_features)

    if features_df.empty:
        raise ValueError("No features extracted")

    os.makedirs("results", exist_ok=True)
    features_df.to_csv(OUTPUT_FILE, index=False)

    print("\nFEATURE EXTRACTION COMPLETED")
    print("Total windows:", len(features_df))
    print("\nWindows per condition:")
    print(features_df["condition"].value_counts())
    print("\nFeatures per window:", len(AXES) * 2)
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
