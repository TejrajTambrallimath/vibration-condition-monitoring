
import csv
import os
import time
from datetime import datetime

from mpu6050.reader import read_acceleration

DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "condition_data.csv")

print("\n=== VIBRATION DATA COLLECTION ===")
print("1. NORMAL running")
print("2. ABNORMAL controlled test")
print("3. STOPPED motor baseline")

choice = input("Select condition (1-3): ").strip()

if choice == "1":
    condition = "NORMAL"
    motor_status = "RUNNING"
elif choice == "2":
    condition = "ABNORMAL"
    motor_status = "RUNNING"
elif choice == "3":
    condition = "STOPPED_BASELINE"
    motor_status = "STOPPED"
else:
    print("Invalid choice. Exiting.")
    raise SystemExit

if motor_status == "RUNNING":
    speed = input("Enter motor PWM setting (30, 50, or 70): ").strip()
    if speed not in ("30", "50", "70"):
        print("Invalid PWM. Exiting.")
        raise SystemExit
    pwm = int(speed)
else:
    pwm = 0

if condition == "ABNORMAL":
    print("Use only a safely prepared abnormal test condition.")
    print("Switch motor power OFF before changing the disc.")
else:
    print("Ensure the setup matches the selected condition.")

input("Press Enter to record for 10 seconds...")

os.makedirs(DATA_DIR, exist_ok=True)
file_exists = os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0

count = 0
start = time.monotonic()

with open(CSV_FILE, "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "timestamp", "accel_x_g", "accel_y_g", "accel_z_g",
            "condition", "motor_status", "pwm_percent"
        ])

    while time.monotonic() - start < 10:
        x, y, z = read_acceleration()
        writer.writerow([
            datetime.now().isoformat(timespec="milliseconds"),
            round(x, 4), round(y, 4), round(z, 4),
            condition, motor_status, pwm
        ])
        count += 1

print("\nRecording completed.")
print("Condition:", condition)
print("Motor status:", motor_status)
print("PWM setting:", pwm)
print("Samples recorded:", count)
print("Saved to:", CSV_FILE)
