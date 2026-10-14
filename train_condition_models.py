
import os
import pandas as pd

from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

DATA_FILE = "data/vibration_features_clean.csv"
RESULTS_DIR = "results"
os.makedirs(RESULTS_DIR, exist_ok=True)

df = pd.read_csv(DATA_FILE)

features = [
    "accel_x_g_rms",
    "accel_x_g_peak_to_peak",
    "accel_y_g_rms",
    "accel_y_g_peak_to_peak",
    "accel_z_g_rms",
    "accel_z_g_peak_to_peak"
]

X = df[features]
y = df["condition"]
groups = df["recording"]

models = {
    "Decision Tree": DecisionTreeClassifier(
        max_depth=4, random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, max_depth=5, random_state=42
    ),
    "SVM": make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf", class_weight="balanced")
    )
}

logo = LeaveOneGroupOut()
results = []
all_predictions = {}

print("\n=== RECORDING-WISE MODEL COMPARISON ===")
print("Each recording is held out as a complete test group.")

for name, model in models.items():
    actual_all = []
    predicted_all = []

    for train_idx, test_idx in logo.split(X, y, groups):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        actual_all.extend(y_test.tolist())
        predicted_all.extend(predictions.tolist())

    accuracy = accuracy_score(actual_all, predicted_all)
    precision = precision_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL", zero_division=0
    )
    recall = recall_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL", zero_division=0
    )
    f1 = f1_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL", zero_division=0
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision_ABNORMAL": precision,
        "Recall_ABNORMAL": recall,
        "F1_ABNORMAL": f1
    })

    all_predictions[name] = (actual_all, predicted_all)

    print(f"\n--- {name} ---")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print("\nConfusion matrix [NORMAL, ABNORMAL]:")
    print(confusion_matrix(
        actual_all, predicted_all,
        labels=["NORMAL", "ABNORMAL"]
    ))
    print("\nClassification report:")
    print(classification_report(
        actual_all, predicted_all, zero_division=0
    ))

results_df = pd.DataFrame(results)
results_df.to_csv(
    os.path.join(RESULTS_DIR, "model_comparison.csv"),
    index=False
)

print("\n=== FINAL COMPARISON ===")
print(results_df.round(4).to_string(index=False))
print("\nSaved results/model_comparison.csv")
