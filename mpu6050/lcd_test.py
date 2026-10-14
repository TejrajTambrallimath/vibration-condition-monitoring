import RPi.GPIO as GPIO
import time

RS = 6
E = 22
D4 = 5
D5 = 13
D6 = 26
D7 = 20

def pulse():
    GPIO.output(E, GPIO.HIGH)
    time.sleep(0.001)
    GPIO.output(E, GPIO.LOW)
    time.sleep(0.001)

def nibble(value):
    for bit, pin in enumerate([D4, D5, D6, D7]):
        GPIO.output(pin, (value >> bit) & 1)
    pulse()

def send(value, mode):
    GPIO.output(RS, mode)
    nibble((value >> 4) & 0x0F)
    nibble(value & 0x0F)

try:
    GPIO.setmode(GPIO.BCM)
    GPIO.setwarnings(False)

    for pin in [RS, E, D4, D5, D6, D7]:
        GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)

    time.sleep(0.05)

    nibble(3)
    time.sleep(0.005)
    nibble(3)
    time.sleep(0.001)
    nibble(3)
    time.sleep(0.001)
    nibble(2)

    send(0x28, 0)
    send(0x0C, 0)
    send(0x06, 0)
    send(0x01, 0)
    time.sleep(0.01)

    send(0x80, 0)
    for char in "LCD TEST OK":
        send(ord(char), 1)

    send(0xC0, 0)
    for char in "RASPBERRY PI":
        send(ord(char), 1)

    print("LCD test running. Press Ctrl+C to stop.")

    while True:
        time.sleep(1)

except KeyboardInterrupt:
    print("LCD test stopped.")

finally:
    GPIO.cleanup()
