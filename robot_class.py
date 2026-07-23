from typing import List, Optional
import servo_class
import time
from leg_class import Leg

class Robot:
    def __init__(self, legs: List[Leg], motor=None):
        self.legs = legs
        self.state = "walking"

        self.transition_time = 0.5          # seconds

    def legs_stand(self):
        for leg in self.legs:
            leg.stand()
        time.sleep(self.transition_time)

    def legs_sit(self):
        for leg in self.legs:
            leg.sit()
        time.sleep(self.transition_time)

    def legs_roll(self):
        for leg in self.legs:
            leg.roll()
        time.sleep(self.transition_time)

    def leg_led_on(self):
        for leg in self.legs:
            leg.set_light(255)

    def leg_led_off(self):
        for leg in self.legs:
            leg.set_light(0)

    def leg_led_blink(self):
        self.leg_led_on()
        time.sleep(0.1)
        self.leg_led_off()

    def walking_gait(self, speed):
        return
        