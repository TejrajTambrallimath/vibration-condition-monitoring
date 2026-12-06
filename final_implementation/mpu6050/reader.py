import smbus
import time

ADDRESS = 0x68
PWR_MGMT_1 = 0x6B
SMPLRT_DIV = 0x19
CONFIG = 0x1A
ACCEL_CONFIG = 0x1C
ACCEL_XOUT_H = 0x3B

# Accelerometer sensitivity for ±4g
ACCEL_SENSITIVITY = 8192.0

bus = smbus.SMBus(1)

# Wake up sensor
bus.write_byte_data(ADDRESS, PWR_MGMT_1, 0x00)
time.sleep(0.1)

# Configure output rate and filter
bus.write_byte_data(ADDRESS, CONFIG, 0x03)
bus.write_byte_data(ADDRESS, SMPLRT_DIV, 9)

# Configure accelerometer range to ±4g
bus.write_byte_data(ADDRESS, ACCEL_CONFIG, 0x08)

# Verify configuration
range_value = bus.read_byte_data(ADDRESS, ACCEL_CONFIG)

if ((range_value >> 3) & 0b11) != 1:
    raise RuntimeError("Failed to configure accelerometer to ±4g")

print("MPU accelerometer configured: ±4g")


def read_raw_data(register):
    high = bus.read_byte_data(ADDRESS, register)
    low = bus.read_byte_data(ADDRESS, register + 1)

    value = (high << 8) | low

    if value >= 32768:
        value -= 65536

    return value


def read_acceleration():
    x = read_raw_data(ACCEL_XOUT_H) / ACCEL_SENSITIVITY
    y = read_raw_data(ACCEL_XOUT_H + 2) / ACCEL_SENSITIVITY
    z = read_raw_data(ACCEL_XOUT_H + 4) / ACCEL_SENSITIVITY

    return x, y, z
