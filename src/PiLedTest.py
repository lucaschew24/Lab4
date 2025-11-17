import RPi.GPIO as GPIO
import time
from time import sleep
from hal import hal_led as led
from hal import hal_input_switch as read_slide_switch

def blink_led(delay):
    led.set_output(0, 1)
    time.sleep(delay)
    led.set_output(0, 0)
    time.sleep(delay)

def main():
    read_slide_switch.init()
    led.init()
    i=0
    while(1):
        if read_slide_switch.read_slide_switch():
            i=0
            blink_led(0.1)
        elif i!=50:
            i=i+1
            blink_led(0.05)

if __name__ == "__main__":
    main()