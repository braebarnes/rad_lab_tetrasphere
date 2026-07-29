import os
os.environ["GPIOZERO_PIN_FACTORY"] = "rpigpio"

from gpiozero import PWMLED

class LED:
    def __init__(self, pin):
        self.pin = pin
        self.led = PWMLED(pin)
        self.brightness = 0

    def set_brightness(self, new_brightness):
        """
        Set LED brightness.
        new_brightness: 0-255
        """
        self.brightness = max(0, min(255, new_brightness))
        self.led.value = self.brightness / 255.0