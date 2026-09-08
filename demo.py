import startup_config
import time
from servo_class import Servo
from leg_class import Leg
from led_class import LED
from robot_class import Robot
from motor_class import Motor
import numpy as np

 
robot_attached = False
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
 
robot = Robot(legs, motor, plotting = plotting, robot_attached = robot_attached) # TODO add motor
 
if plotting: robot.open_plot_window()
 
duration = 1.5  # seconds for each move
#duration = 2 
 
robot.leg_led_blink()
time.sleep(0.1)
robot.leg_led_blink()
time.sleep(0.1)
robot.leg_led_blink()
time.sleep(0.1)
 
time.sleep(0.5)
 
robot.set_legs_stand()
time.sleep(1)
 
while (True):
 
    if (robot_attached): button.wait_for_press()
 
    #time.sleep(3)
 
    #robot.set_legs_home()
    #break
    # robot.move_all_legs(0,0,6,duration)
    # robot.move_all_legs(0,0,-6,duration)
 
    # for i in range(4):
    #     robot.legs[i].move_forward(robot.legs[i]._theta1, robot.legs[i]._theta2, robot.legs[i]._theta3 - 180, 0.5)
 
    # robot.set_roll_speed(1)
    # time.sleep(3)
    # robot.set_roll_speed(0)
 
    # for i in range(4):
    #     robot.legs[i].move_forward(robot.legs[i]._theta1, robot.legs[i]._theta2, robot.legs[i]._theta3 + 170, 0.5)
 
    # time.sleep(0.25)
    # robot.move_all_legs(0,0,-4,duration)
 
    robot.move_all_legs(0,0,1.5,duration)
    robot.move_all_legs(0,0,-2,duration)
    robot.move_all_legs(0,0,3,duration)
 
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
 
    robot.move_all_legs(0,-2,0,duration)
    robot.move_all_legs(0,4,0,duration*2)
    robot.move_all_legs(0,-2,0,duration)
 
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
 
    robot.move_all_legs(0,0,-1,duration)
    robot.move_all_legs(-2,0,0,duration)
    robot.move_all_legs(4,0,0,duration*2)
    robot.move_all_legs(-2,0,0,duration)
 
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
 
    robot.move_legs_circle(2,duration*3)
 
    time.sleep(0.25)
 
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
 
    robot.set_roll_speed(1)
    time.sleep(2)
    robot.set_roll_speed(0)
    time.sleep(0.25)
    robot.set_roll_speed(-1)
    time.sleep(2)
    robot.set_roll_speed(0)
    time.sleep(0.75)
 
    robot.leg_led_blink()
    time.sleep(0.1)
    robot.leg_led_blink()
 
    robot.set_legs_stand()
    time.sleep(1)
 
    xdist = 2.3
 
    duration = duration * 1.4
 
    robot.move_all_legs(0,0,1.5,duration)
    robot.move_all_legs(0,+xdist,0,duration)
   
    robot.legs[3].move( 0,0,1.5, duration)
 
 
    a1 = 90
    a2 = 110
 
    robot.move_leg_forwards(3, 0, -a1, -a2, duration)
    time.sleep(0.5)
 
    robot.legs[3].set_light(255)
 
    #robot.set_roll_speed(-1)
   
    robot.move_leg_forwards(3, 0, 0, -30, duration/3)
 
    robot.move_leg_forwards(3, 0, -0, +30, duration/3)
 
    robot.move_leg_forwards(3, 0, -0, -30, duration/3)
 
    robot.move_leg_forwards(3, 0, -0, 30, duration/3)
 
    time.sleep(0.25)
 
    robot.legs[3].set_light(0)
 
    #robot.set_roll_speed(0)
 
    robot.move_leg_forwards(3, 0, a1, a2, duration)
    # robot.legs[3].move( 0,0,-1.5, duration)
 
 
    robot.move_all_legs(0,-xdist,0,duration)
    robot.move_all_legs(0,0,-1.5,duration)

    if (robot_attached):
        robot.motor.odrv.clear_errors()
        robot.motor.odrv = odrive.find_any()
 
    time.sleep(100000)
    # robot.move_all_legs(0,0,1.5,duration)
    # robot.move_all_legs(0,0,-2,duration)
    # robot.move_all_legs(0,0,3,duration)
    # robot.move_all_legs(0,-3,0,duration)
    # robot.move_all_legs(0,6,0,duration*2)
    # robot.move_all_legs(0,-3,0,duration)
    # robot.move_all_legs(0,0,-1,duration)
    # robot.move_all_legs(-3,0,0,duration)
    # robot.move_all_legs(6,0,0,duration*2)
    # robot.move_all_legs(-3,0,0,duration)
    # robot.move_legs_circle(2.5,duration*3)
 
    # time.sleep(0.25)
 
    # robot.set_roll_speed(1)
    # time.sleep(2)
    # robot.set_roll_speed(0)
    # time.sleep(0.25)
    # robot.set_roll_speed(-1)
    # time.sleep(2)
    # robot.set_roll_speed(0)
 
   
   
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
 