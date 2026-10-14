import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/vehicle_data.csv")

# Use vibration readings and motor speed
features = [
    "accel_x_g",
    "accel_y_g",
    "accel_z_g",
    "motor_speed_percent"
]

X = df[features]
y = df["motor_state"]

# Encode condition labels
encoder = LabelEncoder()
y_encoded = encoder.fit_transform(y)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("\n=== VIBRATION CLASSIFICATION RESULTS ===")
print("Total samples:", len(df))
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))
print("Accuracy:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
print("\nClassification report:")
print(classification_report(
    y_test,
    predictions,
    labels=np.arange(len(encoder.classes_)),
    target_names=encoder.classes_,
    zero_division=0
))

# Save model and label encoder
joblib.dump(
    {"model": model, "encoder": encoder, "features": features},
    "ml_model/motor_condition_model.pkl"
)

print("\nModel saved to ml_model/motor_condition_model.pkl")
