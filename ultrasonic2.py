#!/usr/bin/env python3

import RPi.GPIO as GPIO
from time import time, sleep

TRIG = 17
ECHO = 18
MOTOR = 12


def cleanup():
    GPIO.cleanup()
    GPIO.setmode(GPIO.BCM)

def distance_done_waiting_for_start():
    return GPIO.input(ECHO) != 0

def distance_second():
    return GPIO.input(ECHO) != 1


def distance_start():
    GPIO.output(TRIG, 0)
    sleep(0.000002)
    GPIO.output(TRIG, 1)
    sleep(0.000001)
    GPIO.output(TRIG, 0)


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
    i = 0

    distance = 1000.
    getting_distance = False
    distance_waiting_for_start = False
    distance_started = False
    distance_ts = time()


    pulse_ts = time()
    pulse_state = False
    wait_state = False


    

    while True:
        print(distance, distance_waiting_for_start, distance_started)

        if not getting_distance:
            getting_distance = True
            distance_waiting_for_start = True
            distance_start()

        if distance_waiting_for_start and distance_done_waiting_for_start():
            distance_waiting_for_start = False
            distance_started = True
            distance_ts = time()

        if distance_started and distance_second():
            distance_started = False
            now = time()
            dt = now - distance_ts
            distance_ts = now
            distance = dt * 340. / 2. * 100
            sleep(0.15)
            getting_distance = False


        if not pulse_state and not wait_state:
            if distance < 15.:
                vibrate(True)
            elif distance < 1100:
                pulse_period = (distance - 15) / 300.
                if time() - pulse_ts >= pulse_period:
                    pulse_state = True
                    pulse_ts = time()
                    vibrate(True)
        else:
            if not wait_state:
                if time() - pulse_ts >= 0.1:
                    vibrate(False)
                    pulse_state = False
                    pulse_ts = time() + 0.1
            else:
                pass

if __name__ == "__main__":
    setup()
    try:
        loop()
    except KeyboardInterrupt:
        cleanup()

