import odrive
from odrive.enums import *
import time

from time import sleep

class Motor:
    def __init__(self, robot_attached):
        self.mode = "none"
        self.odrv = None

        if (robot_attached):
            # Find the ODrive (wait until it's connected)
            print("Searching for ODrive...")
            self.odrv = odrive.find_any()
            print("ODrive found!")
            
    def set_to_velocity_control(self):
        # Set control mode to velocity control
        self.odrv.axis0.controller.config.control_mode = CONTROL_MODE_VELOCITY_CONTROL

        # Set input mode to passthrough
        self.odrv.axis0.controller.config.input_mode = INPUT_MODE_PASSTHROUGH

        # Enter closed loop control
        self.odrv.axis0.requested_state = AXIS_STATE_CLOSED_LOOP_CONTROL

        # Wait for state change
        time.sleep(0.25)

    def set_velocity(self, velocity):
        if (self.mode != "velocity"):
            self.set_to_velocity_control()
            self.mode = "velocity"

        self.odrv.axis0.controller.input_vel = velocity