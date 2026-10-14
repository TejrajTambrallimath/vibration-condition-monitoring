
import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier

DATA_FILE = "data/vibration_features_clean.csv"
MODEL_DIR = "ml_model"
MODEL_FILE = os.path.join(
    MODEL_DIR, "vibration_condition_model.pkl"
)

FEATURES = [
    "accel_x_g_rms",
    "accel_x_g_peak_to_peak",
    "accel_y_g_rms",
    "accel_y_g_peak_to_peak",
    "accel_z_g_rms",
    "accel_z_g_peak_to_peak"
]

df = pd.read_csv(DATA_FILE)

X = df[FEATURES]
y = df["condition"]

model = RandomForestClassifier(
    n_estimators=100,
    max_depth=5,
    random_state=42,
    class_weight="balanced"
)

model.fit(X, y)

os.makedirs(MODEL_DIR, exist_ok=True)

joblib.dump(
    {
        "model": model,
        "features": FEATURES
    },
    MODEL_FILE
)

print("\n=== MODEL SAVED SUCCESSFULLY ===")
print("Training windows:", len(df))
print("Classes:", sorted(y.unique()))
print("Features:", len(FEATURES))
print("Saved to:", MODEL_FILE)
print("\nNote: Training fit is not independent test accuracy.")
