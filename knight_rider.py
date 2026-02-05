#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Knight Rider animation")
print("Press Ctrl+C to stop")

try:
    while True:
        for i in list(range(8)) + list(range(6, 0, -1)):
            for led in leds: led.off()
            leds[i].on()
            sleep(0.1)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()