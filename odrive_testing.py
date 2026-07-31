import odrive
from odrive.enums import *
import time

# Find the ODrive (wait until it's connected)
print("Searching for ODrive...")
odrv = odrive.find_any()
print("ODrive found!")

# Set control mode to velocity control
odrv.axis0.controller.config.control_mode = CONTROL_MODE_VELOCITY_CONTROL

# Set input mode to passthrough
odrv.axis0.controller.config.input_mode = INPUT_MODE_PASSTHROUGH

# Enter closed loop control
odrv.axis0.requested_state = AXIS_STATE_CLOSED_LOOP_CONTROL

# Wait for state change
time.sleep(1)

# Set input velocity to 1 count/sec
odrv.axis0.controller.input_vel = 1

time.sleep(2)



odrv.axis0.controller.input_vel = 0

time.sleep(0.25)

odrv.axis0.controller.input_vel = -1


time.sleep(2)

odrv.axis0.controller.input_vel = 0

print("Velocity set to 1 counts/sec")