from typing import List, Optional
from servo_class import Servo
from led_class import LED

class Leg:
    def __init__(self, name, servo1: Servo, servo2: Servo, servo3: Servo, led: LED):
        self.name = name
        self.upper = servo1
        self.middle = servo2
        self.lower = servo3
        self.servos = [self.upper, self.middle, self.lower]
        self.led = led

    def set_light(self, brightness):
        self.led.set_brightness(brightness)

    def stand(self):
        for servo in self.servos:
            servo.set_standing_default()

    def sit(self):
        for servo in self.servos:
            servo.set_sitting_default()

    def roll(self):
        for servo in self.servos:
            servo.set_rolling_default()
        
