#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Stack LED animation")
print("Press Ctrl+C to stop")

try:
    while True:
        for stack in range(8):
            for i in range(7 - stack):
                leds[i].on()
                sleep(0.05)
                leds[i].off()
            leds[7 - stack].on()
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()