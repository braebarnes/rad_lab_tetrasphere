from gpiozero import Button
import time
button= Button(24, pull_up=False)

while True:
    button.wait_for_press()
    print("Button pressed")