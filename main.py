import startup_config
import time
from servo_class import Servo
from leg_class import Leg
from led_class import LED
from robot_class import Robot

servo_pins = startup_config.servo_pins
servo_home_offsets = startup_config.servo_pins
servo_directions = startup_config.servo_directions
led_pins = startup_config.led_pins

num_servos = 12
servos = []

for i in range(num_servos):
    servos.append(Servo(
        startup_config.servo_pins[i], 
        startup_config.servo_directions[i], 
        startup_config.servo_pins[i], 
        startup_config.servo_standing_defaults[i], 
        startup_config.servo_sitting_defaults[i], 
        startup_config.servo_rolling_defaults[i]
        )
    )

legs = []
legs.append(Leg("front right", servos[0], servos[1], servos[2], LED(led_pins[0])))
legs.append(Leg("front left", servos[3], servos[4], servos[5], LED(led_pins[1])))
legs.append(Leg("back right", servos[6], servos[7], servos[8], LED(led_pins[2])))
legs.append(Leg("back left", servos[9], servos[10], servos[11], LED(led_pins[3])))

robot = Robot(legs) # TODO add motor

robot.legs_stand()
robot.leg_led_blink()
time.sleep(2)
robot.legs_sit()
robot.leg_led_blink()
time.sleep(2)
robot.legs_stand()
time.sleep(2)
robot.legs_sit()
time.sleep(2)
robot.legs_roll()
time.sleep(2)
robot.legs_sit()