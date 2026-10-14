import smbus

ADDRESS = 0x68
PWR_MGMT_1 = 0x6B
SMPLRT_DIV = 0x19
CONFIG = 0x1A
ACCEL_XOUT_H = 0x3B

bus = smbus.SMBus(1)

# Wake up the MPU6050 and configure its output rate
bus.write_byte_data(ADDRESS, PWR_MGMT_1, 0x00)
bus.write_byte_data(ADDRESS, CONFIG, 0x03)
bus.write_byte_data(ADDRESS, SMPLRT_DIV, 9)


def read_raw_data(register):
    high = bus.read_byte_data(ADDRESS, register)
    low = bus.read_byte_data(ADDRESS, register + 1)

    value = (high << 8) | low

    if value >= 32768:
        value -= 65536

    return value


def read_acceleration():
    x = read_raw_data(ACCEL_XOUT_H) / 16384.0
    y = read_raw_data(ACCEL_XOUT_H + 2) / 16384.0
    z = read_raw_data(ACCEL_XOUT_H + 4) / 16384.0

    return x, y, z
