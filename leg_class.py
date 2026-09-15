from typing import List, Optional
from servo_class import Servo
from led_class import LED
import numpy as np
import time

class Leg:
    def __init__(self, name, basex, basey, servo1: Servo, servo2: Servo, servo3: Servo, led: LED, robot_attached, L1 = 3.685, L2 = 5.569, L3 = 5.401):
        self.name = name
        self.basex = basex
        self.basey = basey
        self.upper = servo1
        self.middle = servo2
        self.lower = servo3
        self.servos = [self.upper, self.middle, self.lower]
        self.led = led

        self.robot_attached = robot_attached

        self.L1 = L1
        self.L2 = L2
        self.L3 = L3

        self.standing_positions = [self.upper.standing_default, self.middle.standing_default, self.lower.standing_default]
        self.sitting_positions = [self.upper.sitting_default, self.middle.sitting_default, self.lower.sitting_default]
        self.rolling_positions = [self.upper.rolling_default, self.middle.rolling_default, self.lower.rolling_default]

        self._theta1 = self.upper.angle
        self._theta2 = self.middle.angle
        self._theta3 = self.lower.angle

        self._x = 0
        self._y = 0
        self._z = 0

        self._motion_complete = True
        self._motion_last_update_time = 0      #save for later
        self._motion_start_time = 0
        self._forward_start_theta1 = 0
        self._forward_start_theta2 = 0
        self._forward_start_theta3 = 0

        self._x, self._y, self._z = self.get_rel_xyz()

    def set_light(self, brightness):
        self.led.set_brightness(brightness)

    def update_internal_angles(self):
        self._theta1 = self.upper.angle
        self._theta2 = self.middle.angle
        self._theta3 = self.lower.angle

    def stand(self):
        for servo in self.servos:
            servo.set_standing_default()
        self.update_internal_angles()

    def sit(self):
        for servo in self.servos:
            servo.set_sitting_default()
        self.update_internal_angles()

    def roll(self):
        for servo in self.servos:
            servo.set_rolling_default()
        self.update_internal_angles()

    def home(self):
        for servo in self.servos:
            servo.set_home_default()
        self.update_internal_angles()

    def run_forward_kinematics(self, target_theta1, target_theta2, target_theta3, duration, step_time=0.02):
        """ Returns True while running, False when completed"""
        
        if ((abs(target_theta1 - self._theta1) < 1e-5) and (abs(target_theta2 - self._theta2) < 1e-5) and (abs(target_theta3 - self._theta3) < 1e-5)):
            self._motion_complete = True
            return False

        if (self._motion_complete):
            self._forward_start_theta1 = self._theta1
            self._forward_start_theta2 = self._theta2
            self._forward_start_theta3 = self._theta3
            self._motion_last_update_time = time.time()
            self._motion_start_time = time.time()
            self._motion_complete = False
        
        now = time.time()

        if ((now - self._motion_start_time) > (duration + step_time)):  # If the total duration has passed, set to target angles and return False
            #print("leg", self.name, "has arrived at target angles")
            self._motion_complete = True
            return False

        now = time.time()
        if now - self._motion_last_update_time < step_time: return True #it is not time for the next step yet so return true to pass

        t_step = (now - self._motion_last_update_time) / duration  # Fraction of total duration since last update

        # Interpolate each angle
        angle1 = self._theta1 + (target_theta1 - self._forward_start_theta1) * t_step
        angle2 = self._theta2 + (target_theta2 - self._forward_start_theta2) * t_step
        angle3 = self._theta3 + (target_theta3 - self._forward_start_theta3) * t_step

        # clamp values
        if (target_theta1 > self._forward_start_theta1): 
            if (angle1 > target_theta1): angle1 = target_theta1
        else:
            if (angle1 < target_theta1): angle1 = target_theta1

        if (target_theta2 > self._forward_start_theta2): 
            if (angle2 > target_theta2): angle2 = target_theta2
        else:
            if (angle2 < target_theta2): angle2 = target_theta2

        if (target_theta3 > self._forward_start_theta3): 
            if (angle3 > target_theta3): angle3 = target_theta3
        else:
            if (angle3 < target_theta3): angle3 = target_theta3

        self.set_forward_kinematics(angle1, angle2, angle3, degrees=True)
        self._motion_last_update_time = now

        self.update_internal_angles()

        # if (angle1 == target_theta1 and angle2 == target_theta2 and angle3 == target_theta3):
        #     self._motion_complete = True # angles have arrived
        #     return False

        return True

    def run_inverse_kinematics(self, target_x, target_y, target_z, duration, step_time=0.02):
        """ Returns True while running, False when completed. """

        self.update_internal_xyz()

        if ((abs(target_x - self._x) < 1e-5) and (abs(target_y - self._y) < 1e-5) and (abs(target_z - self._z) < 1e-5)):
            self._motion_complete = True
            return False

        # If completed and target is different, initialize trajectory
        if self._motion_complete:
            self._start_x = self._x
            self._start_y = self._y
            self._start_z = self._z
            self._motion_last_update_time = time.time()
            self._motion_complete = False
            self._motion_start_time = time.time()

        now = time.time()

        if ((now - self._motion_start_time) > (duration + step_time)):  # If the total duration has passed, set to target angles and return False
            self._motion_complete = True
            return False

        if now - self._motion_last_update_time < step_time:
            return True  # Not time for the next step

        t_step = (now - self._motion_last_update_time) / duration  # Fraction since last update

        # Linear interpolation for each axis
        interp_x = self._x + (target_x - self._start_x) * t_step
        interp_y = self._y + (target_y - self._start_y) * t_step
        interp_z = self._z + (target_z - self._start_z) * t_step

        # clamp values
        if (target_x > self._start_x): 
            if (interp_x > target_x): interp_x = target_x
        else:
            if (interp_x < target_x): interp_x = target_x

        if (target_y > self._start_y): 
            if (interp_y > target_y): interp_y = target_y
        else:
            if (interp_y < target_y): interp_y = target_y

        if (target_z > self._start_z): 
            if (interp_z > target_z): interp_z = target_z
        else:
            if (interp_z < target_z): interp_z = target_z

        # Do IK and update angles
        self.set_inverse_kinematics(interp_x, interp_y, interp_z)
        self._motion_last_update_time = now

        # Update internal xyz
        self.update_internal_xyz()
        
        # # Check completion
        # if (abs(interp_x - target_x) < 1e-5 and
        #     abs(interp_y - target_y) < 1e-5 and
        #     abs(interp_z - target_z) < 1e-5):
        #     print("true")
        #     self._motion_complete = True

        
        return True

    def move(self, x, y, z, duration):
        targetx, targety, targetz = self.get_rel_xyz()
        targetx += x
        targety += y
        targetz += z
        while self.run_inverse_kinematics(targetx, targety, targetz, duration):
            continue
        return False


    def set_forward_kinematics(self, theta1, theta2, theta3, degrees = True):
        if (degrees):
            self.upper.set_angle(theta1)
            self.middle.set_angle(theta2)
            self.lower.set_angle(theta3)
        else:
            self.upper.set_angle(np.rad2deg(theta1))
            self.middle.set_angle(np.rad2deg(theta2))
            self.lower.set_angle(np.rad2deg(theta3))
        
        self.update_internal_angles()

    def set_inverse_kinematics(self, rel_x, rel_y, rel_z):
        if (self.basex < 0): 
            rel_x = -rel_x
            rel_y = -rel_y
        theta1 = np.arctan2(rel_y, rel_x)

        P2x = self.L1 * np.cos(theta1)
        P2y = self.L1 * np.sin(theta1)

        theta3 = np.arccos(((rel_z)**2 + (rel_x - P2x)**2 + (rel_y - P2y)**2 - self.L2**2 - self.L3**2) / (2 * self.L2 * self.L3))
        theta2 = np.arctan2(-rel_z, np.sqrt((rel_x - P2x)**2 + (rel_y - P2y)**2)) - np.arctan2(self.L3 * np.sin(theta3), self.L2 + self.L3 * np.cos(theta3))

        self.set_forward_kinematics(theta1, theta2, theta3, degrees = False)

    def get_joint_positions(self, display = False):
        # Returns a list of 4 tuples [(x0,y0,z0), (x1,y1,z1), (x2,y2,z2), (x3,y3,z3)]
        # Base at (0,0,0), then each link follows from FK
        theta1 = np.deg2rad(self.upper.angle)
        theta2 = np.deg2rad(self.middle.angle)
        theta3 = np.deg2rad(self.lower.angle)

        L1, L2, L3 = self.L1, self.L2, self.L3

        p1 = np.array([self.basex, self.basey, 0])

        direction_x = 1 if self.basex >= 0 else -1

        if (self.basex < 0 and self.basey < 0 and display): theta1 += np.deg2rad(30)
        if (self.basex < 0 and self.basey > 0 and display): theta1 -= np.deg2rad(30)
        
        p2 = p1 + np.array([direction_x * L1 * np.cos(theta1), direction_x * L1 * np.sin(theta1), 0])
        p3 = p2 + np.array([direction_x * L2 * np.cos(theta1) * np.cos(theta2), direction_x * L2 * np.sin(theta1) * np.cos(theta2), -L2 * np.sin(theta2)])
        pf = p3 + np.array([direction_x *  L3 * np.cos(theta1) * np.cos(theta2 + theta3), direction_x * L3 * np.sin(theta1) * np.cos(theta2 + theta3),-L3 * np.sin(theta2 + theta3)])

        return [tuple(p1), tuple(p2), tuple(p3), tuple(pf)]

    def get_rel_xyz(self):
        abs_pos = self.get_joint_positions()[3] #final point only
        rel_pos = [abs_pos[0] - self.basex, abs_pos[1] - self.basey, abs_pos[2]]
        return rel_pos

    def get_angles(self):
        return [self._theta1, self._theta2, self._theta3]

    def update_internal_xyz(self):
        self._x, self._y, self._z = self.get_rel_xyz()

    def print_servos_single_line(self):
        print("Leg:", self.name, "upper servo:", self.upper.angle, "middle servo:", self.middle.angle, "lower servo:", self.lower.angle)

    def print(self):
        print("Leg:", self.name)
        print("    upper servo:", self.upper.angle)
        print("    middle servo:", self.middle.angle)
        print("    lower servo:", self.lower.angle)
        print("    LED status", self.led.brightness)