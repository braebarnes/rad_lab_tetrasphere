from typing import List, Optional
import servo_class
import numpy as np 
import time
from leg_class import Leg
from motor_class import Motor
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D    # needed for 3D plotting
from imu_class import IMU

class Robot:
    def __init__(self, legs: List[Leg], motor: Motor = None, imu: IMU = None, plotting = False, robot_attached = True, leg_width = 6.86362, leg_height = 5.01285, shell_height = 6.0301):
        self.legs = legs
        self.motor = motor
        self.imu = imu

        self.roll_offset = -3.5 #roll angle offset to correct for IMU mounting angle
        self.roll_angle = 0
        self.roll_pid_integral = 0
        self.roll_pid_previous_error = 0
        self.roll_pid_previous_time = None

        self.roll_kp = 0.7
        self.roll_ki = 0.1
        self.roll_kd = 0.3
        self.roll_integral_limit = 20
        self.roll_output_limit = 45

        self.state = "walking"

        self.leg_width = leg_width
        self.leg_height = leg_height
        self.shell_height = shell_height


        self.transition_time = 0.5          # seconds
        self.plotting = plotting

        self.walking = False
        self.gait_cycle_leg = 0

        self.robot_attached = robot_attached

        self.start_delay_time = 0

    def set_roll_speed(self, velocity):
        if (self.robot_attached): self.motor.set_velocity(velocity)

    # def set_roll_angle(self, set_angle):
    #     roll, pitch, yaw = self.imu.read_data()
    #     self.roll_angle = (self.roll_offset - roll)
        
    #     leg_set_angle = self.roll_angle - set_angle

    #     print("set angle", set_angle)
    #     print("read angle: ", self.roll_angle)
    #     print("leg_set_angle angle: ", leg_set_angle)
    #     print()


    #     if (leg_set_angle > 45): leg_set_angle = 45
    #     elif (leg_set_angle < -45): leg_set_angle = -45

    #     if (set_angle > self.roll_offset):
            
    #         legs_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

    #         self.set_all_legs_seperate_forwards( 
    #             legs_angles[0][0],-58.04 + leg_set_angle,legs_angles[0][2],
    #             legs_angles[1][0],-58.04 + leg_set_angle,legs_angles[1][2],
    #             legs_angles[2][0],-58.04 - leg_set_angle,legs_angles[2][2],
    #             legs_angles[3][0],-58.04 - leg_set_angle,legs_angles[3][2],
    #             0.02)
    #     elif (set_angle < self.roll_offset):

    #         legs_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

    #         self.set_all_legs_seperate_forwards( 
    #             legs_angles[0][0],-58.04 - leg_set_angle,legs_angles[0][2],
    #             legs_angles[1][0],-58.04 - leg_set_angle,legs_angles[1][2],
    #             legs_angles[2][0],-58.04 + leg_set_angle,legs_angles[2][2],
    #             legs_angles[3][0],-58.04 + leg_set_angle,legs_angles[3][2],
    #             0.02)

    def set_roll_angle(self, set_angle):
        roll, pitch, yaw = self.imu.read_data()
        self.roll_angle = (self.roll_offset - roll)
        error = set_angle - self.roll_angle
        now = time.time()

        print("set angle", set_angle)
        print("read angle: ", self.roll_angle)
        

        if self.roll_pid_previous_time is None:
            dt = 0
        else:
            dt = now - self.roll_pid_previous_time

        if dt > 0:
            self.roll_pid_integral += error * dt
            self.roll_pid_integral = max(
                -self.roll_integral_limit,
                min(self.roll_integral_limit, self.roll_pid_integral),
            )
            derivative = (error - self.roll_pid_previous_error) / dt
        else:
            derivative = 0

        correction = (
            self.roll_kp * error
            + self.roll_ki * self.roll_pid_integral
            + self.roll_kd * derivative
        )
        correction = max(
            -self.roll_output_limit,
            min(self.roll_output_limit, correction),
        )

        if (correction > 40): correction = 40
        elif (correction < -40): correction = -40

        print("error: ", error)
        print("correction: ", correction)
        print()

        self.roll_pid_previous_error = error
        self.roll_pid_previous_time = now

        legs_angles = [leg.get_angles() for leg in self.legs]
        self.set_all_legs_seperate_forwards(
            legs_angles[0][0], -58.04 - correction, legs_angles[0][2],
            legs_angles[1][0], -58.04 - correction, legs_angles[1][2],
            legs_angles[2][0], -58.04 + correction, legs_angles[2][2],
            legs_angles[3][0], -58.04 + correction, legs_angles[3][2],
            0.02,
        )
            

    def set_legs_stand(self):
        if (self.state == "rolling"):
            self.set_all_legs_seperate_forwards(
                15,-58.04,-10.71, 
                15,-58.04,-10.71, 
                -15,-58.04,-10.71, 
                -15,-58.04,-10.71, 
                .5)
            self.move_all_legs_forwards(0,70,105,1.5)
            self.move_all_legs(0,0,-3, 1.5)
        else:
            for leg in self.legs:
                leg.stand()
        self.state = "standing"

    def set_legs_sit(self):
        for leg in self.legs:
            leg.sit()

    def set_legs_roll(self):
        if (self.state == "standing"):
            self.move_all_legs(0,0,3, 1)
            self.move_all_legs_forwards(0,-70,-105,1.5)
        self.state = "rolling"
        # for leg in self.legs:
        #     leg.roll()

    def set_legs_home(self):
        for leg in self.legs:
            leg.home()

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

    def robot_forward_kinematics(self, l1, l2, l3, l4, duration):
        """returns True while running and False when done"""

        b1 = self.legs[0].run_forward_kinematics(l1[0],l1[1],l1[2],duration)
        b2 = self.legs[1].run_forward_kinematics(l2[0],l2[1],l2[2],duration)
        b3 = self.legs[2].run_forward_kinematics(l3[0],l3[1],l3[2],duration)
        b4 = self.legs[3].run_forward_kinematics(l4[0],l4[1],l4[2],duration)

        if (b1 == False and b2 == False and b3 == False and b4 == False):
            return False
        return True

    def robot_inverse_kinematics(self, l1, l2, l3, l4, duration):
        """returns True while running and False when done"""

        b1 = self.legs[0].run_inverse_kinematics(l1[0],l1[1],l1[2],duration)
        b2 = self.legs[1].run_inverse_kinematics(l2[0],l2[1],l2[2],duration)
        b3 = self.legs[2].run_inverse_kinematics(l3[0],l3[1],l3[2],duration)
        b4 = self.legs[3].run_inverse_kinematics(l4[0],l4[1],l4[2],duration)
        
        if (b1 == False and b2 == False and b3 == False and b4 == False):
            return False
        return True

    

    def get_leg_deltas(self, leg_number, x, y, z):
        if (self.robot_attached == False):
            return [x,y,z]
        if (leg_number == 1 or leg_number == 2):
            return [x,y,z]
        elif (leg_number == 0 or leg_number == 3):
            return [-x,y,z]

    def move_all_legs(self, x, y, z, duration):

        legs_target_positions = [self.legs[0].get_rel_xyz(), self.legs[1].get_rel_xyz(), self.legs[2].get_rel_xyz(), self.legs[3].get_rel_xyz()]

        for i in range(4):
            deltas = self.get_leg_deltas(i, x, y, z)
            legs_target_positions[i][0] += deltas[0]
            legs_target_positions[i][1] += deltas[1]
            legs_target_positions[i][2] += deltas[2]

        while (self.robot_inverse_kinematics(legs_target_positions[0], legs_target_positions[1], legs_target_positions[2], legs_target_positions[3], duration)):
            if (self.plotting):
                self.plot_window_update()
            continue
        return False

    def move_leg(self, leg_num, x, y, z, duration):
    
        legs_target_positions = [self.legs[0].get_rel_xyz(), self.legs[1].get_rel_xyz(), self.legs[2].get_rel_xyz(), self.legs[3].get_rel_xyz()]

        deltas = self.get_leg_deltas(leg_num, x, y, z)
        legs_target_positions[leg_num][0] += deltas[0]
        legs_target_positions[leg_num][1] += deltas[1]
        legs_target_positions[leg_num][2] += deltas[2]

        while (self.robot_inverse_kinematics(legs_target_positions[0], legs_target_positions[1], legs_target_positions[2], legs_target_positions[3], duration)):
            if (self.plotting):
                self.plot_window_update()
            continue
        return False

    def move_all_legs_seperate_backwards(self, x1, y1, z1, x2, y2, z2, x3, y3, z3, x4, y4, z4, duration):
        
            legs_target_angles = [self.legs[0].get_rel_xyz(), self.legs[1].get_rel_xyz(), self.legs[2].get_rel_xyz(), self.legs[3].get_rel_xyz()]
    
            legs_target_positions[0][0] += x1
            legs_target_positions[0][1] += y1
            legs_target_positions[0][2] += z1

            legs_target_positions[1][0] += x2
            legs_target_positions[1][1] += y2
            legs_target_positions[1][2] += z2

            legs_target_positions[2][0] += x3
            legs_target_positions[2][1] += y3
            legs_target_positions[2][2] += z3

            legs_target_positions[3][0] += x4
            legs_target_positions[3][1] += y4
            legs_target_positions[3][2] += z4
    
            while (self.robot_inverse_kinematics(legs_target_positions[0], legs_target_positions[1], legs_target_positions[2], legs_target_positions[3], duration)):
                    if (self.plotting):
                        self.plot_window_update()
                    continue
            return False

    def move_all_legs_forwards(self, a1, a2, a3, duration):
    
        legs_target_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

        for i in range(4):
            legs_target_angles[i][0] += a1
            legs_target_angles[i][1] += a2
            legs_target_angles[i][2] += a3

        while (self.robot_forward_kinematics(legs_target_angles[0], legs_target_angles[1], legs_target_angles[2], legs_target_angles[3], duration)):
                if (self.plotting):
                    self.plot_window_update()
                continue
        return False

    def set_all_legs_forwards(self, a1, a2, a3, duration):
    
        legs_target_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

        for i in range(4):
            legs_target_angles[i][0] = a1
            legs_target_angles[i][1] = a2
            legs_target_angles[i][2] = a3

        while (self.robot_forward_kinematics(legs_target_angles[0], legs_target_angles[1], legs_target_angles[2], legs_target_angles[3], duration)):
                if (self.plotting):
                    self.plot_window_update()
                continue
        return False

    def move_all_legs_seperate_forwards(self, a11, a12, a13, a21, a22, a23, a31, a32, a33, a41, a42, a43, duration):
        
            legs_target_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]
    
            legs_target_angles[0][0] += a11
            legs_target_angles[0][1] += a12
            legs_target_angles[0][2] += a13

            legs_target_angles[1][0] += a21
            legs_target_angles[1][1] += a22
            legs_target_angles[1][2] += a23

            legs_target_angles[2][0] += a31
            legs_target_angles[2][1] += a32
            legs_target_angles[2][2] += a33

            legs_target_angles[3][0] += a41
            legs_target_angles[3][1] += a42
            legs_target_angles[3][2] += a43
    
            while (self.robot_forward_kinematics(legs_target_angles[0], legs_target_angles[1], legs_target_angles[2], legs_target_angles[3], duration)):
                    if (self.plotting):
                        self.plot_window_update()
                    continue
            return False

    def set_all_legs_seperate_forwards(self, a11, a12, a13, a21, a22, a23, a31, a32, a33, a41, a42, a43, duration):
        
        legs_target_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

        legs_target_angles[0][0] = a11
        legs_target_angles[0][1] = a12
        legs_target_angles[0][2] = a13

        legs_target_angles[1][0] = a21
        legs_target_angles[1][1] = a22
        legs_target_angles[1][2] = a23

        legs_target_angles[2][0] = a31
        legs_target_angles[2][1] = a32
        legs_target_angles[2][2] = a33

        legs_target_angles[3][0] = a41
        legs_target_angles[3][1] = a42
        legs_target_angles[3][2] = a43
    

        while (self.robot_forward_kinematics(legs_target_angles[0], legs_target_angles[1], legs_target_angles[2], legs_target_angles[3], duration)):
                if (self.plotting):
                    self.plot_window_update()
                continue
        return False

    
    def move_leg_forwards(self, leg, a1, a2, a3, duration):
    
        legs_target_angles = [self.legs[0].get_angles(), self.legs[1].get_angles(), self.legs[2].get_angles(), self.legs[3].get_angles()]

        legs_target_angles[leg][0] += a1
        legs_target_angles[leg][1] += a2
        legs_target_angles[leg][2] += a3

        while (self.robot_forward_kinematics(legs_target_angles[0], legs_target_angles[1], legs_target_angles[2], legs_target_angles[3], duration)):
            if (self.plotting):
                self.plot_window_update()
            continue
        return False

    def move_legs_circle(self, radius, duration, steps=100):
    
        base_positions = [
            self.legs[0].get_rel_xyz(),
            self.legs[1].get_rel_xyz(),
            self.legs[2].get_rel_xyz(),
            self.legs[3].get_rel_xyz()
        ]

        self.move_all_legs(radius, 0, 0, duration / 4)

        dt = duration / steps

        for i in range(steps):
            theta = 2 * np.pi * i / steps

            x = radius * np.cos(theta)
            y = radius * np.sin(theta)

            legs_target_positions = [base_positions[j].copy() for j in range(4)]

            for i in range(4):
                deltas = self.get_leg_deltas(i, x, y, 0)
                legs_target_positions[i][0] += deltas[0]
                legs_target_positions[i][1] += deltas[1]
                legs_target_positions[i][2] += deltas[2]  # If you want to move Z (probably 0 for circle)


            # Run this waypoint until every leg reaches it
            while self.robot_inverse_kinematics(
                legs_target_positions[0],
                legs_target_positions[1],
                legs_target_positions[2],
                legs_target_positions[3],
                dt,
            ):
                if self.plotting:
                    self.plot_window_update()

        self.move_all_legs(-radius, 0, 0, duration / 4)

    def run_legs_stand(self, duration):
        """returns True while running and False when done"""
        return self.robot_forward_kinematics(self.legs[0].standing_positions, self.legs[1].standing_positions,self.legs[2].standing_positions,self.legs[3].standing_positions,duration)

    def run_legs_sit(self, duration):
        """returns True while running and False when done"""
        return self.robot_forward_kinematics(self.legs[0].sitting_positions, self.legs[1].sitting_positions,self.legs[2].sitting_positions,self.legs[3].sitting_positions,duration)

    def run_legs_rolling(self, duration):
        """returns True while running and False when done"""
        return self.robot_forward_kinematics(self.legs[0].rolling_positions, self.legs[1].rolling_positions,self.legs[2].rolling_positions,self.legs[3].rolling_positions,duration)
    
    def run_set_points_test(self):
        self.set_legs_stand()
        self.leg_led_blink()
        time.sleep(2)
        self.set_legs_sit()
        self.leg_led_blink()
        time.sleep(2)
        self.set_legs_stand()
        time.sleep(2)
        self.set_legs_sit()
        time.sleep(2)
        self.set_legs_roll()
        time.sleep(2)
        self.set_legs_sit()


    def get_leg_base_positions(self):
        return_list = []
        for leg in self.legs:
            return_list.append((np.array([leg.basex, leg.basey, 0])))
        return return_list

    
    def initialize_gait_cycle(self):
        self.set_legs_stand()
        self.move_all_legs(0,0,1, 0.5)
        self.walking = True
        self.gait_cycle_leg = 1

    def move_single_gait(self, speed, stride_length):
        self.update_gait_cycle(speed, stride_length)
        self.update_gait_cycle(speed, stride_length)
        self.update_gait_cycle(speed, stride_length)
        self.update_gait_cycle(speed, stride_length)

    def update_gait_cycle(self, speed, stride_length):

        self.legs[self.gait_cycle_leg].set_light(255)
        
        stride_height = 2

        if (self.gait_cycle_leg == 1):
            self.move_all_legs(0,-stride_length/2,0, speed)
        elif (self.gait_cycle_leg == 0):
            self.move_all_legs(0,stride_length/2,0, speed)
        elif (self.gait_cycle_leg == 2):
            self.move_all_legs(0,-stride_length,0, speed*2.4)
        elif (self.gait_cycle_leg == 3):
            self.move_all_legs(0,stride_length/2,0, speed)
        #self.move_all_legs(0,-1.5,0, speed)

        current_leg_num = (self.gait_cycle_leg) % 4
        self.move_leg(current_leg_num, 0,0,stride_height,speed)
        self.move_leg(current_leg_num, 0,stride_length,0,speed)
        self.move_leg(current_leg_num, 0,0,-stride_height,speed)

        self.legs[self.gait_cycle_leg].set_light(0)
        if (self.gait_cycle_leg == 0): self.gait_cycle_leg = 2
        elif (self.gait_cycle_leg == 2): self.gait_cycle_leg = 3
        elif (self.gait_cycle_leg == 3): self.gait_cycle_leg = 1
        elif (self.gait_cycle_leg == 1): self.gait_cycle_leg = 0   

        if (self.gait_cycle_leg == 1):
            self.move_all_legs(0,-stride_length/2,0, speed)   
    
    def update_gait_cycle_2(self, speed):

        self.legs[self.gait_cycle_leg].set_light(255)
        
        stride_length = 4
        stride_height = 1.5

        #move_all_legs_seperate_backwards

        if (self.gait_cycle_leg == 1):
            self.move_all_legs(0,-stride_length/2,0, speed)
            self.move_leg(self.gait_cycle_leg, 0,0,stride_height,speed/3)
            self.move_leg(self.gait_cycle_leg, 0,0,stride_height,speed/3)
            self.move_leg(self.gait_cycle_leg, 0,0,stride_height,speed/3)
        elif (self.gait_cycle_leg == 0):
            self.move_all_legs(0,stride_length/2,0, speed)
        elif (self.gait_cycle_leg == 2):
            self.move_all_legs(0,-stride_length,0, speed)
        elif (self.gait_cycle_leg == 3):
            self.move_all_legs(0,stride_length/2,0, speed)
        #self.move_all_legs(0,-1.5,0, speed)

        # current_leg_num = (self.gait_cycle_leg) % 4
        # self.move_leg(current_leg_num, 0,0,stride_height,speed/3)
        # self.move_leg(current_leg_num, 0,stride_length,0,speed)
        # self.move_leg(current_leg_num, 0,0,-stride_height,speed/3)

        self.legs[self.gait_cycle_leg].set_light(0)
        if (self.gait_cycle_leg == 0): self.gait_cycle_leg = 2
        elif (self.gait_cycle_leg == 2): self.gait_cycle_leg = 3
        elif (self.gait_cycle_leg == 3): self.gait_cycle_leg = 1
        elif (self.gait_cycle_leg == 1): self.gait_cycle_leg = 0   

        if (self.gait_cycle_leg == 1):
            self.move_all_legs(0,-stride_length/2,0, speed)  

    def delay(self, delay_time):
        self.start_delay_time = time.time()
        while (time.time() - (delay_time) < self.start_delay_time):
            if (self.plotting):
                self.plot_window_update()
        self.start_delay_time = 0


    def open_plot_window(self):
        plt.ion()  # Interactive mode ON
        self.fig = plt.figure()
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.plot_initialized = True
        self.plotting = True
        self.plot_window_update()  # Initial plot

    def plot_window_update(self):
        if not hasattr(self, 'plot_initialized'):
            self.open_plot_window()
        self.ax.cla()  # Clear the axes

        for leg in self.legs:
            positions = leg.get_joint_positions(display=True)
            xs, ys, zs = zip(*positions)
            self.ax.plot(xs, ys, zs, marker='o')  # Plot the linkage as a line

        points = self.get_leg_base_positions()
        p1, p2, p3, p4 = points
        p5 = np.array([0,0,-self.shell_height])

        # Plot base
        self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]], color="black") # p1-p2
        self.ax.plot([p1[0], p3[0]], [p1[1], p3[1]], [p1[2], p3[2]], color="black") # p1-p3
        self.ax.plot([p2[0], p4[0]], [p2[1], p4[1]], [p2[2], p4[2]], color="black") # p2-p4
        self.ax.plot([p3[0], p4[0]], [p3[1], p4[1]], [p3[2], p4[2]], color="black") # p3-p4

        self.ax.plot([p1[0], p5[0]], [p1[1], p5[1]], [p1[2], p5[2]], color="black") # p3-p4
        self.ax.plot([p2[0], p5[0]], [p2[1], p5[1]], [p2[2], p5[2]], color="black") # p3-p4
        self.ax.plot([p3[0], p5[0]], [p3[1], p5[1]], [p3[2], p5[2]], color="black") # p3-p4
        self.ax.plot([p4[0], p5[0]], [p4[1], p5[1]], [p4[2], p5[2]], color="black") # p3-p4

        self.ax.set_xlabel('X')
        self.ax.set_ylabel('Y')
        self.ax.set_zlabel('Z')
        self.ax.set_title('Leg Linkage Visualization')
        self.ax.set_xlim([-15, 15])
        self.ax.set_ylim([-15, 15])
        self.ax.set_zlim([-15, 5])

        plt.draw()
        plt.pause(0.01)