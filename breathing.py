#!/usr/bin/env python3
from gpiozero import LED, PWMLED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Breathing animation")
print("Press Ctrl+C to stop")

try:
    while True:
        for brightness in list(range(0, 100, 5)) + list(range(100, 0, -5)):
            for led in leds:
                led.value = brightness / 100
            sleep(0.03)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()