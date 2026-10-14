import time
import sys
import select
import RPi.GPIO as GPIO
import smbus

# Motor driver pins: BCM numbering
IN1 = 23
IN2 = 24
ENA = 25

# LCD pins: BCM numbering, 4-bit mode
LCD_RS = 6
LCD_E = 22
LCD_D4 = 5
LCD_D5 = 13
LCD_D6 = 26
LCD_D7 = 20

# MPU6050 settings
I2C_BUS = 1
MPU_ADDR = 0x68
PWR_MGMT_1 = 0x6B
ACCEL_XOUT_H = 0x3B

LCD_WIDTH = 16
LCD_CMD = False
LCD_CHR = True
LCD_LINE_1 = 0x80
LCD_LINE_2 = 0xC0

bus = None
pwm = None
motor_running = False
motor_speed = 25
running = True# ---------- LCD FUNCTIONS ----------

def lcd_pulse():
    GPIO.output(LCD_E, GPIO.LOW)
    time.sleep(0.0005)
    GPIO.output(LCD_E, GPIO.HIGH)
    time.sleep(0.0005)
    GPIO.output(LCD_E, GPIO.LOW)
    time.sleep(0.0005)


def lcd_nibble(value):
    pins = [LCD_D4, LCD_D5, LCD_D6, LCD_D7]

    for bit, pin in enumerate(pins):
        GPIO.output(pin, (value >> bit) & 1)

    lcd_pulse()


def lcd_byte(value, mode):
    GPIO.output(LCD_RS, mode)
    lcd_nibble((value >> 4) & 0x0F)
    lcd_nibble(value & 0x0F)

    if value in (0x01, 0x02):
        time.sleep(0.002)


def lcd_init():
    time.sleep(0.05)

    GPIO.output(LCD_RS, GPIO.LOW)
    GPIO.output(LCD_E, GPIO.LOW)

    lcd_nibble(0x03)
    time.sleep(0.005)
    lcd_nibble(0x03)
    time.sleep(0.001)
    lcd_nibble(0x03)
    lcd_nibble(0x02)

    lcd_byte(0x28, LCD_CMD)
    lcd_byte(0x0C, LCD_CMD)
    lcd_byte(0x06, LCD_CMD)
    lcd_byte(0x01, LCD_CMD)
    time.sleep(0.005)


def lcd_line(text, address):
    lcd_byte(address, LCD_CMD)
    text = str(text)[:LCD_WIDTH].ljust(LCD_WIDTH)

    for char in text:
        lcd_byte(ord(char), LCD_CHR)# ---------- MPU6050 FUNCTIONS ----------

def read_axis(register):
    high = bus.read_byte_data(MPU_ADDR, register)
    low = bus.read_byte_data(MPU_ADDR, register + 1)

    value = (high << 8) | low

    if value >= 32768:
        value -= 65536

    # Convert raw reading to acceleration in g
    return value / 16384.0


def read_acceleration():
    ax = read_axis(ACCEL_XOUT_H)
    ay = read_axis(ACCEL_XOUT_H + 2)
    az = read_axis(ACCEL_XOUT_H + 4)

    return ax, ay, az# ---------- MOTOR FUNCTIONS ----------

def start_motor():
    global motor_running

    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    pwm.ChangeDutyCycle(motor_speed)
    motor_running = True

    print("Motor started at", motor_speed, "%")


def stop_motor():
    global motor_running

    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)
    pwm.ChangeDutyCycle(0)
    motor_running = False

    print("Motor stopped")


def set_speed(speed):
    global motor_speed

    motor_speed = speed

    if motor_running:
        pwm.ChangeDutyCycle(motor_speed)

    print("Motor speed set to", motor_speed, "%")# ---------- MAIN PROGRAM ----------

try:
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    # Configure motor pins
    GPIO.setup(IN1, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(IN2, GPIO.OUT, initial=GPIO.LOW)
    GPIO.setup(ENA, GPIO.OUT, initial=GPIO.LOW)

    pwm = GPIO.PWM(ENA, 1000)
    pwm.start(0)

    # Configure LCD pins
    lcd_pins = [
        LCD_RS, LCD_E,
        LCD_D4, LCD_D5, LCD_D6, LCD_D7
    ]

    for pin in lcd_pins:
        GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)

    lcd_init()

    # Initialize MPU6050
    bus = smbus.SMBus(I2C_BUS)
    bus.write_byte_data(MPU_ADDR, PWR_MGMT_1, 0)
    time.sleep(0.1)

    lcd_line("Vibration System", LCD_LINE_1)
    lcd_line("Motor STOPPED", LCD_LINE_2)
    time.sleep(2)

    print("\n=== VIBRATION MONITOR ===")
    print("r = Run motor")
    print("s = Stop motor")
    print("l = Low speed (25%)")
    print("m = Medium speed (50%)")
    print("h = High speed (75%)")
    print("e = Exit program")

    while running:
        ready, _, _ = select.select([sys.stdin], [], [], 0)

        if ready:
            command = sys.stdin.readline().strip().lower()

            if command == "r":
                start_motor()
            elif command == "s":
                stop_motor()
            elif command == "l":
                set_speed(25)
            elif command == "m":
                set_speed(50)
            elif command == "h":
                set_speed(75)
            elif command == "e":
                running = False
                break

        # Read acceleration
        try:
            ax, ay, az = read_acceleration()
        except OSError as error:
            print("MPU6050 communication error:", error)
            lcd_line("Sensor error", LCD_LINE_1)
            lcd_line("Check I2C wires", LCD_LINE_2)
            time.sleep(0.5)
            continue

        # Update LCD
        lcd_line(f"X:{ax:+.2f} Y:{ay:+.2f}", LCD_LINE_1)

        state = "RUN" if motor_running else "STOP"
        lcd_line(f"Z:{az:+.2f} {state}", LCD_LINE_2)

        # Print readings to Terminal
        print(
            f"X={ax:+.3f} g | "
            f"Y={ay:+.3f} g | "
            f"Z={az:+.3f} g | "
            f"Motor={state} | Speed={motor_speed}%"
        )

        time.sleep(0.2)

except KeyboardInterrupt:
    print("\nProgram interrupted.")

except Exception as error:
    print("Program error:", error)

finally:
    # Stop motor before cleanup
    try:
        if pwm is not None:
            pwm.ChangeDutyCycle(0)
            pwm.stop()

        GPIO.output(IN1, GPIO.LOW)
        GPIO.output(IN2, GPIO.LOW)
    except Exception:
        pass

    if bus is not None:
        bus.close()

    GPIO.cleanup()
    print("Motor stopped. GPIO cleanup complete.")