
import pandas as pd
import numpy as np

FILE = "data/vehicle_data.csv"

df = pd.read_csv(FILE)

axes = ["accel_x_g", "accel_y_g", "accel_z_g"]

print("\n=== VIBRATION FEATURE ANALYSIS ===")

for state, group in df.groupby("motor_state"):
    acceleration = group[axes].to_numpy()

    # Remove the mean acceleration on each axis
    dynamic = acceleration - acceleration.mean(axis=0)

    # Overall RMS of the changing acceleration
    rms = np.sqrt(np.mean(dynamic ** 2))

    # Standard deviation of each axis
    std = dynamic.std(axis=0)

    print(f"\nMotor state: {state}")
    print(f"Samples: {len(group)}")
    print(f"X variation: {std[0]:.4f} g")
    print(f"Y variation: {std[1]:.4f} g")
    print(f"Z variation: {std[2]:.4f} g")
    print(f"Dynamic RMS: {rms:.4f} g")

print("\nAnalysis complete. Original CSV unchanged.")
