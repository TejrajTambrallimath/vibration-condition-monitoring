import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

MODEL_PATH = Path("ml_model/vibration_condition_model.pkl")
WINDOW_SIZE = 100

TEST_FILES = {
    "NORMAL": Path("data/independent_test_NORMAL_20261015_015231.csv"),
    "ABNORMAL": Path("data/independent_test_ABNORMAL_20261015_020235.csv"),
}

FEATURES = [
    "accel_x_g_rms",
    "accel_x_g_peak_to_peak",
    "accel_y_g_rms",
    "accel_y_g_peak_to_peak",
    "accel_z_g_rms",
    "accel_z_g_peak_to_peak",
]


def extract_features(df):
    rows = []

    for start in range(0, len(df) - WINDOW_SIZE + 1, WINDOW_SIZE):
        window = df.iloc[start:start + WINDOW_SIZE]
        row = {}

        for axis in ["x", "y", "z"]:
            values = window[f"accel_{axis}_g"].to_numpy(dtype=float)
            values = values - np.mean(values)

            row[f"accel_{axis}_g_rms"] = np.sqrt(np.mean(values ** 2))
            row[f"accel_{axis}_g_peak_to_peak"] = (
                np.max(values) - np.min(values)
            )

        rows.append(row)

    return pd.DataFrame(rows, columns=FEATURES)


def main():
    bundle = joblib.load(MODEL_PATH)
    model = bundle["model"]

    if bundle["features"] != FEATURES:
        raise ValueError("Model feature names do not match.")

    all_X = []
    all_y = []

    for label, path in TEST_FILES.items():
        df = pd.read_csv(path)

        if set(df["condition"].unique()) != {label}:
            raise ValueError(f"Unexpected labels in {path}")

        X = extract_features(df)

        if X.empty:
            raise ValueError(f"Not enough samples in {path}")

        all_X.append(X)
        all_y.extend([label] * len(X))

        print(f"{label}: {len(df)} samples, {len(X)} windows")

    X_test = pd.concat(all_X, ignore_index=True)
    y_test = np.array(all_y)
    predictions = model.predict(X_test)

    print("\n=== INDEPENDENT TEST RESULTS ===")
    print(f"Windows: {len(y_test)}")
    print(f"Accuracy: {accuracy_score(y_test, predictions):.4f}")
    print("\nConfusion matrix (NORMAL, ABNORMAL):")
    print(confusion_matrix(
        y_test, predictions, labels=["NORMAL", "ABNORMAL"]
    ))
    print("\nClassification report:")
    print(classification_report(
        y_test, predictions,
        labels=["NORMAL", "ABNORMAL"],
        zero_division=0,
        digits=4,
    ))

    output = Path("results/independent_test_predictions.csv")
    output.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({
        "actual": y_test,
        "predicted": predictions,
    }).to_csv(output, index=False)

    print("\nPredictions saved to:", output)
    print("These results are preliminary and apply to the recorded test setup.")


if __name__ == "__main__":
    main()
