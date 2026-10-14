import csv
import os
from datetime import datetime

DATA_DIR = "data"
CSV_FILE = os.path.join(DATA_DIR, "vehicle_data.csv")


def log_reading(x, y, z, motor_speed, motor_state):
    os.makedirs(DATA_DIR, exist_ok=True)

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writerow([
                "timestamp",
                "accel_x_g",
                "accel_y_g",
                "accel_z_g",
                "motor_speed_percent",
                "motor_state"
            ])

        writer.writerow([
            datetime.now().isoformat(timespec="milliseconds"),
            round(x, 4),
            round(y, 4),
            round(z, 4),
            motor_speed,
            motor_state
        ])
