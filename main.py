import startup_config
import time
from servo_class import Servo
from leg_class import Leg
from led_class import LED
from robot_class import Robot
from motor_class import Motor
import numpy as np

robot_attached = True
plotting = not robot_attached

if (robot_attached):
    from adafruit_servokit import ServoKit

    servo_controller = ServoKit(channels=16)

    for i in range(16):
        servo_controller.servo[i].actuation_range = 270
        servo_controller.servo[i].set_pulse_width_range(500, 2500)
else:
    servo_controller = None

servo_pins = startup_config.servo_pins
servo_home_offsets = startup_config.servo_pins
servo_directions = startup_config.servo_directions
led_pins = startup_config.led_pins

num_servos = 12
servos = []

for i in range(num_servos):
    servos.append(Servo(
        servo_controller,
        robot_attached,
        startup_config.servo_pins[i], 
        startup_config.servo_directions[i], 
        startup_config.servo_home_offsets[i], 
        startup_config.servo_standing_defaults[i], 
        startup_config.servo_sitting_defaults[i], 
        startup_config.servo_rolling_defaults[i],
        )
    )

legs = []
legs.append(Leg("front right", startup_config.base_width / 2, startup_config.base_height / 2, servos[0], servos[1], servos[2], LED(led_pins[0], robot_attached)))
legs.append(Leg("front left", -startup_config.base_width / 2, startup_config.base_height / 2, servos[3], servos[4], servos[5], LED(led_pins[1], robot_attached)))
legs.append(Leg("back right", startup_config.base_width / 2, -startup_config.base_height / 2, servos[6], servos[7], servos[8], LED(led_pins[2], robot_attached)))
legs.append(Leg("back left", -startup_config.base_width / 2, -startup_config.base_height / 2, servos[9], servos[10], servos[11], LED(led_pins[3], robot_attached)))

motor = Motor()

robot = Robot(legs, motor, plotting = plotting, robot_attached = robot_attached) # TODO add motor

if plotting: robot.open_plot_window()

duration = 0.35  # seconds for each move

robot.set_legs_stand()
time.sleep(1)

while (True):

    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
    time.sleep(0.1)

    robot.move_all_legs(0,0,1.5,duration)
    robot.legs[2].set_light(0)
    robot.move_all_legs(0,0,-2,duration)
    robot.legs[2].set_light(255)
    robot.move_all_legs(0,0,3,duration)
    robot.legs[2].set_light(0)
    robot.move_all_legs(0,-3,0,duration)
    robot.move_all_legs(0,6,0,duration*2)
    robot.move_all_legs(0,-3,0,duration)
    robot.move_all_legs(0,0,-1,duration)
    robot.move_all_legs(-3,0,0,duration)
    robot.move_all_legs(6,0,0,duration*2)
    robot.move_all_legs(-3,0,0,duration)
    robot.move_legs_circle(2.5,duration*3)

    time.sleep(0.25)

    robot.set_roll_speed(1)
    time.sleep(2)
    robot.set_roll_speed(0)
    time.sleep(0.25)
    robot.set_roll_speed(-1)
    time.sleep(2)
    robot.set_roll_speed(0)

    break
    
    # gait_speed = 0.75
    # robot.initialize_gait_cycle()
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # robot.update_gait_cycle(gait_speed)
    # break

    
