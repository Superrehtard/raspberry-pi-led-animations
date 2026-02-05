#!/usr/bin/env python3
from gpiozero import LED
from time import sleep

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

print("Ping Pong animation")
print("Press Ctrl+C to stop")

try:
    start_index = 0
    end_index = 2
    forward = True
    while True:
        # light up only 3 at a time
        for i in range(8):
            if i >= start_index and i <=end_index:
                leds[i].on()
            else:
                leds[i].off()
        sleep(0.1)

        if forward:
            start_index += 1
            end_index += 1
        else:
            start_index -= 1
            end_index -= 1

        if start_index == 6 or start_index == 0:
            forward = not forward
            # Pause when switching direction
            sleep(0.2)
        
except KeyboardInterrupt:
    print("\nStopping...")
    for led in leds:
        led.off()