
import csv
import time
from datetime import datetime
from pathlib import Path

from mpu6050.reader import read_acceleration

# Recording configuration
DURATION_SECONDS = 60
SAMPLE_INTERVAL_SECONDS = 0.01
PWM_PERCENT = 30
CONDITION = "ABNORMAL"

DATA_DIR = Path("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Unique filename: never overwrite previous test recordings
run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = DATA_DIR / f"independent_test_{CONDITION}_{run_id}.csv"

FIELDS = [
    "timestamp",
    "accel_x_g",
    "accel_y_g",
    "accel_z_g",
    "condition",
    "motor_status",
    "pwm_percent",
]

print("\n=== INDEPENDENT NORMAL TEST ===")
print(f"Duration: {DURATION_SECONDS} seconds")
print(f"Expected motor PWM: {PWM_PERCENT}%")
print("1. Secure the motor and rotating disc.")
print("2. Run main.py in another terminal.")
print("3. Set the motor to 30% PWM and wait for stable operation.")
input("Press ENTER when the motor is running steadily...")

samples = 0
errors = 0
consecutive_errors = 0
max_consecutive_errors = 10
start_time = time.monotonic()
end_time = start_time + DURATION_SECONDS
last_report = start_time
interrupted = False

try:
    with output_file.open("x", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=FIELDS)
        writer.writeheader()

        while time.monotonic() < end_time:
            sample_start = time.monotonic()

            try:
                x, y, z = read_acceleration()

                # Reject invalid sensor values; never invent replacements.
                if not all(
                    isinstance(v, (int, float)) and abs(v) <= 20
                    for v in (x, y, z)
                ):
                    raise ValueError("Invalid acceleration reading")

                writer.writerow({
                    "timestamp": datetime.now().isoformat(),
                    "accel_x_g": x,
                    "accel_y_g": y,
                    "accel_z_g": z,
                    "condition": CONDITION,
                    "motor_status": "RUNNING",
                    "pwm_percent": PWM_PERCENT,
                })

                samples += 1
                consecutive_errors = 0

            except (OSError, ValueError) as error:
                errors += 1
                consecutive_errors += 1
                print(f"\nSensor read failed ({errors} total): {error}")

                if consecutive_errors >= max_consecutive_errors:
                    print("Too many consecutive errors; stopping safely.")
                    break

                time.sleep(0.1)
                continue

            # Keep an approximate sampling interval without accumulating
            # unnecessary delays from processing.
            remaining = SAMPLE_INTERVAL_SECONDS - (
                time.monotonic() - sample_start
            )
            if remaining > 0:
                time.sleep(remaining)

            if time.monotonic() - last_report >= 10:
                elapsed = time.monotonic() - start_time
                print(
                    f"Elapsed: {elapsed:.0f}s | "
                    f"Samples: {samples} | Read errors: {errors}"
                )
                csvfile.flush()
                last_report = time.monotonic()

except KeyboardInterrupt:
    interrupted = True
    print("\nRecording stopped by user.")

except Exception as error:
    print(f"\nRecording failed: {error}")

finally:
    elapsed = time.monotonic() - start_time
    print("\n=== RECORDING SUMMARY ===")
    print(f"Elapsed time: {elapsed:.2f} seconds")
    print(f"Successful samples: {samples}")
    print(f"Failed sensor reads: {errors}")
    print(f"Saved file: {output_file}")

    if (
        not interrupted
        and elapsed >= DURATION_SECONDS
        and samples > 0
        and consecutive_errors < max_consecutive_errors
    ):
        print("Status: TIME COMPLETED; inspect error rate before accepting.")
    else:
        print("Status: INCOMPLETE or interrupted; do not treat as a full test.")
