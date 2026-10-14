import RPi.GPIO as GPIO
from time import sleep

# GPIO pins (BCM numbering)
in1 = 24
in2 = 23
en = 25

temp1 = 1

GPIO.setmode(GPIO.BCM)

GPIO.setup(in1, GPIO.OUT)
GPIO.setup(in2, GPIO.OUT)
GPIO.setup(en, GPIO.OUT)

# Initially motor OFF
GPIO.output(in1, GPIO.LOW)
GPIO.output(in2, GPIO.LOW)

# PWM on EN pin
p = GPIO.PWM(en, 1000)   # 1000 Hz
p.start(25)              # Start at 25% duty cycle

print("\n")
print("Motor Control")
print("--------------------------------")
print("r = run")
print("s = stop")
print("f = forward")
print("b = backward")
print("l = low speed")
print("m = medium speed")
print("h = high speed")
print("e = exit")
print("--------------------------------")
print()

try:

    while True:

        x = input("Enter command: ").lower()

        if x == 'r':
            print("Run")

            if temp1 == 1:
                GPIO.output(in1, GPIO.HIGH)
                GPIO.output(in2, GPIO.LOW)
                print("Forward")
            else:
                GPIO.output(in1, GPIO.LOW)
                GPIO.output(in2, GPIO.HIGH)
                print("Backward")

        elif x == 's':
            print("Stop")

            GPIO.output(in1, GPIO.LOW)
            GPIO.output(in2, GPIO.LOW)

        elif x == 'f':
            print("Forward")

            GPIO.output(in1, GPIO.HIGH)
            GPIO.output(in2, GPIO.LOW)

            temp1 = 1

        elif x == 'b':
            print("Backward")

            GPIO.output(in1, GPIO.LOW)
            GPIO.output(in2, GPIO.HIGH)

            temp1 = 0

        elif x == 'l':
            print("Low speed")
            p.ChangeDutyCycle(25)

        elif x == 'm':
            print("Medium speed")
            p.ChangeDutyCycle(50)

        elif x == 'h':
            print("High speed")
            p.ChangeDutyCycle(75)

        elif x == 'e':
            print("Exiting...")
            break

        else:
            print("Wrong command.")
            print("Use r, s, f, b, l, m, h or e.")

except KeyboardInterrupt:
    print("\nProgram interrupted.")

finally:
    GPIO.output(in1, GPIO.LOW)
    GPIO.output(in2, GPIO.LOW)
    p.stop()
    GPIO.cleanup()
    print("GPIO cleanup completed.")
