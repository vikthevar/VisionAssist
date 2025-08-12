#!/usr/bin/env python3

import RPi.GPIO as GPIO
from time import time, sleep

TRIG = 17
ECHO = 18
MOTOR = 12


def cleanup():
    GPIO.cleanup()
    GPIO.setmode(GPIO.BCM)


def distance():
    GPIO.output(TRIG, 0)
    sleep(0.000002)
    GPIO.output(TRIG, 1)
    sleep(0.000001)
    GPIO.output(TRIG, 0)
    while GPIO.input(ECHO) == 0:
        pass

    
    t = time()

    while GPIO.input(ECHO) == 1:
        pass

    dt = time() - t
    return dt * 340. / 2 * 100

def vibrate(s: bool):
    GPIO.output(MOTOR, GPIO.HIGH if s else GPIO.LOW)

def pulse(duration):
    vibrate(False)
    sleep(duration) 
    vibrate(True)
    sleep(0.1)
    vibrate(False)

def setup():
    cleanup()

    GPIO.setup(TRIG, GPIO.OUT)
    GPIO.setup(ECHO, GPIO.IN)

    GPIO.setup(MOTOR, GPIO.OUT)
    vibrate(False)

def loop():
    while True:
        d = distance()
        print(d)

        if d < 50:
            vibrate(True)

        elif d <= 1100: 
            pulse((d - 50.) / 200.)

        else:
            vibrate(False)

        sleep(0.15)


if __name__ == "__main__":
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        cleanup()

