import time
import threading
import queue
import RPi.GPIO as GPIO

from mpu6050.reader import read_acceleration
from motor.controller import setup, forward, backward, stop, cleanup

commands = queue.Queue()
motor_speed = 50
motor_running = False
motor_direction = "f"


def keyboard_input():
    while True:
        command = input().strip().lower()
        commands.put(command)
        if command == "q":
            break


pwm = None

try:
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)

    pwm = setup()
    stop(pwm)

    print("\n=== Vibration Monitoring ===")
    print("Enter a command at any time:")
    print("f = forward | b = backward | s = stop")
    print("1 = 30% speed | 2 = 50% speed")
    print("3 = 70% speed | 4 = 90% speed")
    print("q = quit")
    print("Sensor readings will continue automatically.\n")

    threading.Thread(target=keyboard_input, daemon=True).start()

    while True:
        # Read sensor continuously
        x, y, z = read_acceleration()

        print(
            f"\rX: {x:+.3f} g | Y: {y:+.3f} g | Z: {z:+.3f} g",
            end="",
            flush=True
        )

        # Process any available commands without waiting
        while not commands.empty():
            command = commands.get_nowait()

            if command == "f":
                motor_direction = "f"
                forward(pwm, motor_speed)
                motor_running = True
                print(f"\nMotor forward at {motor_speed}%")

            elif command == "b":
                motor_direction = "b"
                backward(pwm, motor_speed)
                motor_running = True
                print(f"\nMotor backward at {motor_speed}%")

            elif command == "s":
                stop(pwm)
                motor_running = False
                print("\nMotor stopped")

            elif command in ("1", "2", "3", "4"):
                motor_speed = {"1": 30, "2": 50, "3": 70, "4": 90}[command]

                if motor_running:
                    if motor_direction == "f":
                        forward(pwm, motor_speed)
                    else:
                        backward(pwm, motor_speed)

                print(f"\nMotor speed set to {motor_speed}%")

            elif command == "q":
                raise KeyboardInterrupt

            elif command:
                print("\nUnknown command")


        time.sleep(0.05)

except KeyboardInterrupt:
    print("\nStopping monitoring...")

except Exception as error:
    print("\nError:", error)

finally:
    if pwm is not None:
        try:
            cleanup(pwm)
        except Exception:
            pass

    GPIO.cleanup()
    print("GPIO cleanup completed")
