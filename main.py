import machine
import time

led_pin = machine.Pin("LED", machine.Pin.OUT)  # GPIO pin 25 controls the onboard LED
button = machine.Pin(1, machine.Pin.IN, machine.Pin.PULL_UP)

while True:
    if not button.value():
        led_pin.on()
        time.sleep(1)
        led_pin.off()
        time.sleep(1)