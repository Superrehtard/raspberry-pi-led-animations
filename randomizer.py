#!/usr/bin/env python3
from gpiozero import LED
from time import sleep, time
import random

# GPIO pins for 8 LEDs (BCM numbering)
LED_PINS = [4, 17, 27, 22, 23, 24, 25, 8]
leds = [LED(pin) for pin in LED_PINS]

ANIMATION_DURATION = 60  # seconds per animation

def all_off():
    for led in leds:
        led.off()

def ping_pong(duration):
    start_index = 0
    end_index = 2
    forward = True
    end_time = time() + duration
    
    while time() < end_time:
        for i in range(8):
            if i >= start_index and i <= end_index:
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
        
        if start_index == 5 or start_index == 0:
            forward = not forward
            sleep(0.2)

def binary_counter(duration):
    end_time = time() + duration
    count = 0
    
    while time() < end_time:
        for i in range(8):
            leds[i].value = (count >> i) & 1
        count = (count + 1) % 256
        sleep(0.1)

def knight_rider(duration):
    end_time = time() + duration
    
    while time() < end_time:
        for i in list(range(8)) + list(range(6, 0, -1)):
            if time() >= end_time:
                break
            all_off()
            leds[i].on()
            sleep(0.08)

def fill_drain(duration):
    end_time = time() + duration
    
    while time() < end_time:
        # Fill up
        for i in range(8):
            if time() >= end_time:
                break
            leds[i].on()
            sleep(0.1)
        # Drain
        for i in range(7, -1, -1):
            if time() >= end_time:
                break
            leds[i].off()
            sleep(0.1)

def converge_diverge(duration):
    end_time = time() + duration
    
    while time() < end_time:
        # Converge
        for i in range(4):
            if time() >= end_time:
                break
            leds[i].on()
            leds[7 - i].on()
            sleep(0.1)
        # Diverge
        for i in range(3, -1, -1):
            if time() >= end_time:
                break
            leds[i].off()
            leds[7 - i].off()
            sleep(0.1)

def random_twinkle(duration):
    end_time = time() + duration
    
    while time() < end_time:
        i = random.randint(0, 7)
        leds[i].toggle()
        sleep(0.05)

def stack(duration):
    end_time = time() + duration
    
    while time() < end_time:
        all_off()
        for stack_pos in range(8):
            if time() >= end_time:
                break
            # LED slides across
            for i in range(7 - stack_pos):
                if time() >= end_time:
                    break
                leds[i].on()
                sleep(0.05)
                leds[i].off()
            # LED lands on stack
            leds[7 - stack_pos].on()
        sleep(0.5)  # Pause when full

# List of all animations
ANIMATIONS = [
    ("Ping Pong", ping_pong),
    ("Binary Counter", binary_counter),
    ("Knight Rider", knight_rider),
    ("Fill & Drain", fill_drain),
    ("Converge & Diverge", converge_diverge),
    ("Random Twinkle", random_twinkle),
    ("Stack", stack),
]

print("Animation Shuffle")
print(f"Each animation plays for {ANIMATION_DURATION} seconds")
print("Press Ctrl+C to stop")

try:
    while True:
        # Pick a random animation
        name, animation_func = random.choice(ANIMATIONS)
        print(f"\nNow playing: {name}")
        
        all_off()
        animation_func(ANIMATION_DURATION)

except KeyboardInterrupt:
    print("\nStopping...")
    all_off()