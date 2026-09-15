import startup_config
import time
from servo_class import Servo
from leg_class import Leg
from led_class import LED
from robot_class import Robot
from motor_class import Motor
import numpy as np
from imu_class import IMU

 
robot_attached = True
plotting = not robot_attached

if (robot_attached):
        
    #need to run venv after python3 -m venv .venv --system-site-packages
    from gpiozero import Button
    import time
    button = Button(24, pull_up=False)
 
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
led_pins = startup_config.led_pins
servo_directions = startup_config.servo_directions
 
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
legs.append(Leg("front right", startup_config.base_width / 2, startup_config.base_height / 2, servos[0], servos[1], servos[2], LED(led_pins[0], robot_attached), robot_attached))
legs.append(Leg("front left", -startup_config.base_width / 2, startup_config.base_height / 2, servos[3], servos[4], servos[5], LED(led_pins[1], robot_attached), robot_attached))
legs.append(Leg("back right", startup_config.base_width / 2, -startup_config.base_height / 2, servos[6], servos[7], servos[8], LED(led_pins[2], robot_attached), robot_attached))
legs.append(Leg("back left", -startup_config.base_width / 2, -startup_config.base_height / 2, servos[9], servos[10], servos[11], LED(led_pins[3], robot_attached), robot_attached))
 
motor = Motor(robot_attached)

imu = IMU(serial_port='/dev/serial0')
 
robot = Robot(legs, motor, imu, plotting = plotting, robot_attached = robot_attached) # TODO add motor
 
if plotting: robot.open_plot_window()
 
duration = 0.4  # seconds for each move
#duration = 2 
 
robot.leg_led_blink()
time.sleep(0.1)
robot.leg_led_blink()
time.sleep(0.1)
robot.leg_led_blink()
time.sleep(0.1)
 
time.sleep(0.5)
 
#robot.set_legs_stand()
#robot.delay(1)

#robot.set_legs_home()
#time.sleep(100)
 
while (True):
 
    
    # gait_speed = 0.2
    # stride_length = 4
    # robot.initialize_gait_cycle()
    # robot.move_single_gait(gait_speed, stride_length)
    # robot.move_single_gait(gait_speed, stride_length)
    # robot.move_single_gait(gait_speed, stride_length)
    # robot.move_single_gait(gait_speed, stride_length)

    # robot.move_all_legs(0,0,-1, 0.5)

    # break
    
    
    
    
    #robot.set_legs_roll()

    start_time = time.time()
    while (time.time() - start_time < 15):
        robot.set_roll_angle(0)

    # start_time = time.time()
    # while (time.time() - start_time < 3):
    #     angle = (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    # start_time = time.time()
    # while (time.time() - start_time < 6):
    #     angle = 30 - (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    # start_time = time.time()
    # while (time.time() - start_time < 3):
    #     angle = -30 + (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    #robot.set_legs_stand()

    break

    # start_time = time.time()
    # while (time.time() - start_time < 3):
    #     angle = (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    # start_time = time.time()
    # while (time.time() - start_time < 6):
    #     angle = 30 - (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    # start_time = time.time()
    # while (time.time() - start_time < 3):
    #     angle = -30 + (time.time() - start_time) / 3 * 30
    #     robot.set_roll_angle(angle)

    # robot.set_all_legs_seperate_forwards(
    #     15,-58.04,-10.71, 
    #     15,-58.04,-10.71, 
    #     -15,-58.04,-10.71, 
    #     -15,-58.04,-10.71, 
    #     0.75)

    # robot.move_all_legs_forwards(0,70,105,1.5)

    # robot.move_all_legs(0,0,-3, 1.5)
    
    # break

    #robot.set_angle(0)

    # for i in range(25):
    #     robot.set_roll_speed(i)
    #     robot.delay(0.5)

    # robot.delay(1.5)

    # for i in range(25):
    #     robot.set_roll_speed(24 -i)
    #     robot.delay(0.5)


    # robot.move_all_legs_seperate_forwards(
    #                              0,-45,0,
    #                              0, -45, 0,
    #                              0, 30, 0,
    #                              0, 30, 0,
    #                              1)
    # robot.delay(1.5)

    # robot.move_all_legs_seperate_forwards( 
    #                                  0,75,0,
    #                                  0, 75, 0,
    #                                  0, -75, 0,
    #                                  0, -75, 0,
    #                                  2)
    # robot.delay(20)

    # robot.move_all_legs_seperate_forwards( 
    #                                  0,-30,0,
    #                                  0, -30, 0,
    #                                  0, 45, 0,
    #                                  0, 45, 0,
    #                                  1)

    # robot.delay(1)

    # robot.set_roll_speed(0)

    # robot.move_all_legs_forwards(0,75,90,2)

    # robot.move_all_legs(0,0,-3, 1)

    # # robot.initialize_gait_cycle()
    # # robot.move_single_gait(gait_speed)

    # robot.delay(60)
    break
 