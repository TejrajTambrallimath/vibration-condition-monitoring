
import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier

DATA_FILE = "results/final_vibration_features.csv"
MODEL_DIR = "ml_model"

MODEL_FILE = os.path.join(
    MODEL_DIR,
    "final_vibration_condition_rf.pkl"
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

print("\n=== FINAL RANDOM FOREST MODEL SAVED ===")
print("Training windows:", len(df))
print("Classes:", sorted(y.unique()))
print("Features:", len(FEATURES))
print("Trees:", model.n_estimators)
print("Maximum depth:", model.max_depth)
print("Saved to:", MODEL_FILE)

print("\nNote: Training fit is not independent test accuracy.")
