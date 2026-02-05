#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Binary Counter animation")
print("Press Ctrl+C to stop")

try:
    while True:
        for count in range(256):
            for i in range(8):
                leds[i].value = (count >> i) & 1
            sleep(0.1)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()