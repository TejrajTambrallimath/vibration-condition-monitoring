import time
from mpu6050.reader import read_acceleration
from data_logger import log_reading

print("=== CSV Data Recording ===")
print("1. Motor OFF")
print("2. Motor ON at low speed (30%)")
print("3. Motor ON at medium speed (50%)")
print("4. Motor ON at high speed (70%)")

choice = input("Select condition (1-4): ").strip()

conditions = {
    "1": (0, "OFF"),
    "2": (30, "LOW"),
    "3": (50, "MEDIUM"),
    "4": (70, "HIGH"),
}

if choice not in conditions:
    print("Invalid selection. Exiting.")
    raise SystemExit

motor_speed, motor_state = conditions[choice]

if motor_state == "OFF":
    print("Ensure the motor is stopped.")
else:
    print(f"Ensure the motor is already running at {motor_speed}% speed.")

input("When the setup is ready, press Enter to record for 10 seconds...")

duration = 10
start = time.monotonic()
count = 0

while time.monotonic() - start < duration:
    x, y, z = read_acceleration()
    log_reading(x, y, z, motor_speed, motor_state)
    count += 1

print("\nRecording completed!")
print("Samples recorded:", count)
print("Condition:", motor_state)
print("Motor speed:", motor_speed, "%")
print("File: data/vehicle_data.csv")
