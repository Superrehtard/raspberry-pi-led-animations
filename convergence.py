#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Converge/Diverge animation")
print("Press Ctrl+C to stop")

try:
    while True:
        for i in range(4):
            leds[i].on()
            leds[7-i].on()
            sleep(0.1)
        for i in range(4):
            leds[i].off()
            leds[7-i].off()
            sleep(0.1)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()