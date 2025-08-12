#!/usr/bin/env python3

import RPi.GPIO as GPIO
import PCF8591 as ADC
from time import time, sleep

MOTOR = 27


def cleanup():
    GPIO.cleanup()
    GPIO.setmode(GPIO.BCM)


def vibrate(s: bool):
    print(s)
    GPIO.output(MOTOR, GPIO.HIGH if s else GPIO.LOW)

def pulse(duration):
    vibrate(True)
    sleep(duration)
    vibrate(False)

def setup():
    cleanup()

    ADC.setup(0x48)
    GPIO.setup(MOTOR, GPIO.OUT)
    vibrate(False)


def loop():
    i = 0
    j = 0

    p = 80

    in_dark_loop = False
    in_bright_loop = False

    while True:
        i += 1
        sleep(0.05)
        
        # get measurement every 150ms
        if i % 3 == 0:
            p = ADC.read(0)
            print(p)

        if not in_bright_loop and not in_dark_loop:
            if p < 60:
                in_bright_loop = True
                j = i
            elif p > 120:
                in_dark_loop = True
                j = i
            else:
                continue

        if in_bright_loop:
            # on for 100ms, off for 100, on for 100, off for 700
            if i - j == 0:
                vibrate(True)
            elif i - j == 3:
                vibrate(False)
            elif i - j == 6:
                vibrate(True)
            elif i - j == 9:
                vibrate(False)
            elif i - j == 20:
                in_bright_loop = False


        if in_dark_loop:
            if i - j == 0:
                vibrate(True)
            elif i - j == 3:
                vibrate(False)
            elif i - j == 20:
                in_dark_loop = False






if __name__ == "__main__":
    setup()

    try:
        loop()
    except KeyboardInterrupt:

        cleanup()

