import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

RS = 6
E = 22
D4 = 5
D5 = 13
D6 = 26
D7 = 20

DATA_PINS = [D4, D5, D6, D7]


def pulse():
    GPIO.output(E, GPIO.HIGH)
    time.sleep(0.001)
    GPIO.output(E, GPIO.LOW)
    time.sleep(0.001)


def nibble(value):
    for bit, pin in enumerate(DATA_PINS):
        GPIO.output(pin, (value >> bit) & 1)
    pulse()


def send(value, mode):
    GPIO.output(RS, mode)
    nibble((value >> 4) & 0x0F)
    nibble(value & 0x0F)

    if value in (0x01, 0x02) and mode == GPIO.LOW:
        time.sleep(0.003)


def lcd_init():
    for pin in [RS, E] + DATA_PINS:
        GPIO.setup(pin, GPIO.OUT, initial=GPIO.LOW)

    time.sleep(0.05)
    nibble(3)
    time.sleep(0.005)
    nibble(3)
    time.sleep(0.001)
    nibble(3)
    time.sleep(0.001)
    nibble(2)

    send(0x28, GPIO.LOW)
    send(0x0C, GPIO.LOW)
    send(0x06, GPIO.LOW)
    send(0x01, GPIO.LOW)


def lcd_clear():
    send(0x01, GPIO.LOW)


def lcd_write(text, line=1):
    address = 0x80 if line == 1 else 0xC0
    send(address, GPIO.LOW)

    text = str(text)[:16].ljust(16)

    for char in text:
        send(ord(char), GPIO.HIGH)
if __name__ == "__main__":
    try:
        lcd_init()
        lcd_clear()
        lcd_write("Vibration Monitor", 1)
        lcd_write("Status: NORMAL", 2)

        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        pass
    finally:
        lcd_clear()
        GPIO.cleanup()
