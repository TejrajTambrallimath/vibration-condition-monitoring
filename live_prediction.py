import time
import joblib
import pandas as pd
from mpu6050.reader import read_acceleration

# Load trained model
saved = joblib.load("ml_model/motor_condition_model.pkl")
model = saved["model"]
encoder = saved["encoder"]
features = saved["features"]

print("\n=== LIVE VIBRATION MONITORING ===")
print("Press Ctrl+C to stop.")

try:
    speed = int(input(
        "\nEnter current motor PWM (0, 30, 50, or 70): "
    ))

    if speed not in [0, 30, 50, 70]:
        print("Invalid input. Enter 0, 30, 50, or 70.")
    else:
        print("\nMonitoring started...\n")

        while True:
            x, y, z = read_acceleration()

            # Use column names matching the training dataset
            readings = pd.DataFrame(
                [[x, y, z, speed]],
                columns=features
            )

            prediction = model.predict(readings)[0]
            condition = encoder.inverse_transform(
                [prediction]
            )[0]

            print(
                f"X: {x:+.3f} g | "
                f"Y: {y:+.3f} g | "
                f"Z: {z:+.3f} g | "
                f"PWM: {speed}% | "
                f"Predicted state: {condition}"
            )

            time.sleep(0.5)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")

except Exception as error:
    print("\nError:", error)
