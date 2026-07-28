import startup_config
import time
from servo_class import Servo
from leg_class import Leg
from led_class import LED
from robot_class import Robot
import numpy as np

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
legs.append(Leg("front right", startup_config.base_width / 2, startup_config.base_height / 2, servos[0], servos[1], servos[2], LED(led_pins[0])))
legs.append(Leg("front left", -startup_config.base_width / 2, startup_config.base_height / 2, servos[3], servos[4], servos[5], LED(led_pins[1])))
legs.append(Leg("back right", startup_config.base_width / 2, -startup_config.base_height / 2, servos[6], servos[7], servos[8], LED(led_pins[2])))
legs.append(Leg("back left", -startup_config.base_width / 2, -startup_config.base_height / 2, servos[9], servos[10], servos[11], LED(led_pins[3])))

robot = Robot(legs) # TODO add motor

#robot.run_set_points_test()
robot.open_plot_window()

robot.set_legs_stand()
robot.plot_window_update()

l1_xyz = list(robot.legs[0].get_rel_xyz())
l2_xyz = list(robot.legs[1].get_rel_xyz())
l3_xyz = list(robot.legs[2].get_rel_xyz())
l4_xyz = list(robot.legs[3].get_rel_xyz())

legs_list = [l1_xyz, l2_xyz, l3_xyz, l4_xyz]


duration = 2  # seconds for each move


robot.set_legs_stand()
robot.plot_window_update()

while (True):
    # while(robot.legs[1].run_inverse_kinematics(l2_xyz[0], l2_xyz[1], l2_xyz[2],duration)):
    #     robot.plot_window_update()

    # while(robot.move_all_legs(0,0,1,duration)):
    #      robot.plot_window_update()

    # while(robot.move_all_legs(0,0,2,duration)):
    #          robot.plot_window_update()
    robot.move_all_legs(0,0,1,duration)
    robot.move_all_legs(0,0,2,duration)
    robot.move_all_legs(0,0,1,duration)

    for leg in legs_list:
        leg[0] = leg[0]
        leg[1] = leg[1]
        leg[2] = leg[2] + 2

    while(robot.robot_inverse_kinematics(l1_xyz, l2_xyz, l3_xyz, l4_xyz, duration)):
        robot.plot_window_update()

    print("done")

    for leg in legs_list:
        leg[0] = leg[0] - 2
        leg[1] = leg[1] - 2
        leg[2] = leg[2] - 6

        
    while(robot.robot_inverse_kinematics(l1_xyz, l2_xyz, l3_xyz, l4_xyz, duration)):
        robot.plot_window_update()

    
