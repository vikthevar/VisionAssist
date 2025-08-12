#!/usr/bin/env python3

import RPi.GPIO as GPIO
from time import time, sleep

TRIG = 11
ECHO = 12
BUZZER = 13

GPIO.cleanup()
GPIO.setmode(GPIO.BOARD)

def cleanup():
    GPIO.cleanup()

def setup():
    cleanup()
    GPIO.setmode(GPIO.BOARD)

    GPIO.setup(TRIG, GPIO.OUT)
    GPIO.setup(ECHO, GPIO.IN)

    GPIO.setup(BUZZER, GPIO.OUT)
    GPIO.output(BUZZER, GPIO.HIGH)


def distance():
    GPIO.output(TRIG, 0)
    sleep(0.000002)
    GPIO.output(TRIG, 1)
    sleep(0.000001)
    GPIO.output(TRIG, 0)

    while GPIO.input(ECHO) == 0:
        pass

    time1 = time()

    while GPIO.input(ECHO) == 1:
        pass

    time2 = time()

    duration = time2 - time1
    return duration * 340 / 2 * 100

def buzzer_on():
    GPIO.output(BUZZER, GPIO.LOW)

def buzzer_off():
    GPIO.output(BUZZER, GPIO.HIGH)

def beep(duration):
    buzzer_on()
    sleep(duration)
    buzzer_off()
    sleep(duration) 

def loop():
    while True:
        d = distance()
        print(d, 'cm')
        
        if d < 5:
            buzzer_on()
        elif d < 30:
            beep((d - 5) / 50.)
        else:
            buzzer_off()

        sleep(0.3)


if __name__ == "__main__":
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        cleanup()

