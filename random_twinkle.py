#!/usr/bin/env python3
from gpiozero import LED
from time import sleep
import random

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Random twinkle animation")
print("Press Ctrl+C to stop")

try:
    while True:
        # Turn on random LED
        i = random.randint(0, 7)
        leds[i].on()
        sleep(0.1)
        leds[i].off()
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()