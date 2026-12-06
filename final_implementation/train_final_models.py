
import os
import time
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

DATA_FILE = "results/final_vibration_features.csv"
RESULTS_DIR = "results/final_model_results"

os.makedirs(RESULTS_DIR, exist_ok=True)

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
groups = df["recording"]

if set(y.unique()) != {"NORMAL", "ABNORMAL"}:
    raise ValueError("Dataset must contain NORMAL and ABNORMAL classes.")

if groups.nunique() != 6:
    raise ValueError("Expected exactly 6 independent recordings.")

if df[FEATURES].isnull().any().any():
    raise ValueError("Feature dataset contains missing values.")

models = {
    "Decision Tree": DecisionTreeClassifier(
        max_depth=4,
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=5,
        random_state=42,
        class_weight="balanced"
    ),

    "SVM": make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf", class_weight="balanced")
    )
}

logo = LeaveOneGroupOut()
results = []

print("\n==============================================")
print("FINAL VIBRATION CONDITION MODEL EVALUATION")
print("==============================================")
print("Total windows:", len(df))
print("Independent recordings:", groups.nunique())
print("Validation: Leave-One-Recording-Out")

for name, model in models.items():

    actual_all = []
    predicted_all = []
    fold_scores = []

    start_time = time.perf_counter()

    for train_idx, test_idx in logo.split(X, y, groups):

        X_train = X.iloc[train_idx]
        X_test = X.iloc[test_idx]

        y_train = y.iloc[train_idx]
        y_test = y.iloc[test_idx]

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        actual_all.extend(y_test.tolist())
        predicted_all.extend(predictions.tolist())

        fold_scores.append(
            accuracy_score(y_test, predictions)
        )

    elapsed = time.perf_counter() - start_time

    accuracy = accuracy_score(actual_all, predicted_all)

    precision = precision_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL",
        zero_division=0
    )

    recall = recall_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL",
        zero_division=0
    )

    f1 = f1_score(
        actual_all, predicted_all,
        pos_label="ABNORMAL",
        zero_division=0
    )

    cm = confusion_matrix(
        actual_all,
        predicted_all,
        labels=["NORMAL", "ABNORMAL"]
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision_ABNORMAL": precision,
        "Recall_ABNORMAL": recall,
        "F1_ABNORMAL": f1,
        "Mean_Fold_Accuracy": sum(fold_scores) / len(fold_scores),
        "Evaluation_Time_Seconds": elapsed
    })

    print("\n----------------------------------------------")
    print(name)
    print("----------------------------------------------")

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")
    print(f"Mean fold accuracy: {sum(fold_scores)/len(fold_scores):.4f}")

    print("\nConfusion Matrix:")
    print("[[True NORMAL, False ABNORMAL],")
    print(" [False NORMAL, True ABNORMAL]]")
    print(cm)

    print("\nClassification Report:")
    print(classification_report(
        actual_all,
        predicted_all,
        labels=["NORMAL", "ABNORMAL"],
        zero_division=0
    ))

    print("Total evaluation time:", round(elapsed, 4), "seconds")

    pd.DataFrame({
        "Actual": actual_all,
        "Predicted": predicted_all
    }).to_csv(
        os.path.join(
            RESULTS_DIR,
            name.lower().replace(" ", "_") + "_predictions.csv"
        ),
        index=False
    )

    pd.DataFrame(cm).to_csv(
        os.path.join(
            RESULTS_DIR,
            name.lower().replace(" ", "_") + "_confusion_matrix.csv"
        ),
        index=False
    )

results_df = pd.DataFrame(results)

results_df.to_csv(
    os.path.join(RESULTS_DIR, "model_comparison.csv"),
    index=False
)

print("\n==============================================")
print("FINAL MODEL COMPARISON")
print("==============================================")

print(results_df.round(4).to_string(index=False))

print("\nResults saved in:", RESULTS_DIR)
