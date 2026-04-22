import board
from digitalio import DigitalInOut, Direction
from analogio import AnalogIn
from time import sleep

# setup pins
microphone = AnalogIn(board.IO1)

status = DigitalInOut(board.IO17)
status.direction = Direction.OUTPUT

led_pins = [
    board.IO21,
    board.IO26, # type: ignore
    board.IO47,
    # do the rest...
    board.IO33, # type: ignore
    board.IO34, # type: ignore
    board.IO48,
    board.IO35,
    board.IO36,
    board.IO37,
    board.IO38,
    board.IO39
]

leds = [DigitalInOut(pin) for pin in led_pins]

for led in leds:
    led.direction = Direction.OUTPUT

# main loop
while True:
    volume = microphone.value
    min_volume = 24000 #deals with the damn background noise lighting up the first 3-5 LEDs
    max_volume = 49000 # hits the 2nd to top LED but i cant hit top without screaming

    num_leds_on = min(int(((volume - min_volume) / (max_volume - min_volume)) * 11), 11)
    num_leds_on = max(num_leds_on, 0)    
    #print(volume)

    for i in range(11):
        if i < num_leds_on:
            leds[i].value = True  # Turn on LED
        else:
            leds[i].value = False  # Turn off LED


