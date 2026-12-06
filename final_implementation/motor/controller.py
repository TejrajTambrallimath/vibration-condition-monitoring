import RPi.GPIO as GPIO

IN1 = 24
IN2 = 23
ENA = 25

def setup():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)

    GPIO.setup(IN1, GPIO.OUT)
    GPIO.setup(IN2, GPIO.OUT)
    GPIO.setup(ENA, GPIO.OUT)

    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)

    pwm = GPIO.PWM(ENA, 1000)
    pwm.start(0)

    return pwm


def forward(pwm, speed=25):
    GPIO.output(IN1, GPIO.HIGH)
    GPIO.output(IN2, GPIO.LOW)
    pwm.ChangeDutyCycle(speed)


def backward(pwm, speed=25):
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.HIGH)
    pwm.ChangeDutyCycle(speed)


def stop(pwm):
    pwm.ChangeDutyCycle(0)
    GPIO.output(IN1, GPIO.LOW)
    GPIO.output(IN2, GPIO.LOW)


def cleanup(pwm):
    if pwm is not None:
        try:
            pwm.ChangeDutyCycle(0)
        except Exception:
            pass

        try:
            pwm.stop()
        except Exception:
            pass

    GPIO.cleanup()


