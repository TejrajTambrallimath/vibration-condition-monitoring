import smbus
import time

bus = smbus.SMBus(1)
address = 0x68

# Wake up the MPU6050
bus.write_byte_data(address, 0x6B, 0)

def read_axis(register):
    high = bus.read_byte_data(address, register)
    low = bus.read_byte_data(address, register + 1)

    value = (high << 8) | low

    if value >= 32768:
        value -= 65536

    return value / 16384.0

try:
    while True:
        ax = read_axis(0x3B)
        ay = read_axis(0x3D)
        az = read_axis(0x3F)

        print(f"X: {ax:.3f} g | Y: {ay:.3f} g | Z: {az:.3f} g")
        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nSensor test stopped.")

finally:
    bus.close()
