class LED:
    def __init__(self, pin, robot_attached):
        self.pin = pin
        self.robot_attached = robot_attached
        if (self.robot_attached):
            import os
            os.environ["GPIOZERO_PIN_FACTORY"] = "rpigpio"

            from gpiozero import PWMLED

            self.led = PWMLED(pin)
        self.brightness = 0

    def set_brightness(self, new_brightness):
        """
        Set LED brightness.
        new_brightness: 0-255
        """
        self.brightness = max(0, min(255, new_brightness))
        if (self.robot_attached): self.led.value = self.brightness / 255.0