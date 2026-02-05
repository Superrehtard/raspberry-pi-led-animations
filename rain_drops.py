#!/usr/bin/env python3
from gpiozero import LED, PWMLED
from time import sleep
import random

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Rain drops animation")
print("Press Ctrl+C to stop")

try:
    while True:
        i = random.randint(0, 7)
        leds[i].value = 1.0
        for brightness in range(100, 0, -10):
            leds[i].value = brightness / 100
            sleep(0.02)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()