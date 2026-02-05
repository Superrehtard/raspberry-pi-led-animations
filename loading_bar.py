#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Loading bar animation")
print("Press Ctrl+C to stop")

try:
    while True:
        # Fill up (left to right)
        for i in range(8):
            leds[i].on()
            sleep(0.1)
        
        # Pause when full
        sleep(0.5)
        
        # Empty (left to right)
        for i in range(8):
            leds[i].off()
            sleep(0.1)
        
        # Pause when empty
        sleep(0.3)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()