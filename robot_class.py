from typing import List, Optional
import servo_class
import numpy as np 
import time
from leg_class import Leg
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D    # needed for 3D plotting


class Robot:
    def __init__(self, legs: List[Leg], motor=None, leg_width = 6.86362, leg_height = 5.01285, shell_height = 6.0301):
        self.legs = legs
        self.state = "walking"
        self.leg_width = leg_width
        self.leg_height = leg_height
        self.shell_height = shell_height

        self.transition_time = 0.5          # seconds
        self.plotting = False

        self.walking = False
        self.gait_cycle_leg = 0

    def set_legs_stand(self):
        for leg in self.legs:
            leg.stand()

    def set_legs_sit(self):
        for leg in self.legs:
            leg.sit()

    def set_legs_roll(self):
        for leg in self.legs:
            leg.roll()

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

    def move_all_legs(self, x, y, z, duration):

        legs_list = [self.legs[0].get_rel_xyz(), self.legs[1].get_rel_xyz(), self.legs[2].get_rel_xyz(), self.legs[3].get_rel_xyz()]

        for leg in [legs_list[1], legs_list[2]]:
            leg[0] = leg[0] + x
            leg[1] = leg[1] + y
            leg[2] = leg[2] + z

        for leg in [legs_list[0], legs_list[3]]:
            leg[0] = leg[0] - x
            leg[1] = leg[1] + y
            leg[2] = leg[2] + z

        while (self.robot_inverse_kinematics(legs_list[0], legs_list[1], legs_list[2], legs_list[3], duration)):
            if (self.plotting):
                self.plot_window_update()
            continue
        return False

    def circle(self, radius, duration, steps=100):
    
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

            # Copy the original positions
            legs_list = [pos.copy() for pos in base_positions]

            # Right legs move opposite in X
            for leg in [legs_list[1], legs_list[2]]:
                leg[0] += x
                leg[1] += y

            # Left legs
            for leg in [legs_list[0], legs_list[3]]:
                leg[0] -= x
                leg[1] += y

            # Run this waypoint until every leg reaches it
            while self.robot_inverse_kinematics(
                legs_list[0],
                legs_list[1],
                legs_list[2],
                legs_list[3],
                dt,
            ):
                if self.plotting:
                    self.plot_window_update()

        self.move_all_legs(-radius, 0, 0, duration / 4)

    def initialize_gait_cycle(self):
        self.set_legs_stand
        self.move_all_legs(0,0,-1, 1)
        self.walking = True
        self.gait_cycle_leg = 1

    def update_gait_cycle(self, speed):
        current_leg = self.legs[(self.gait_cycle_leg - 1) % 4]
        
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

    def walking_gait(self, speed):
        return

    def get_leg_base_positions(self):
        return_list = []
        for leg in self.legs:
            return_list.append((np.array([leg.basex, leg.basey, 0])))
        return return_list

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
            positions = leg.get_joint_positions()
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