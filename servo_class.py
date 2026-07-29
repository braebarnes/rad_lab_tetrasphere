from time import sleep

class Servo:
    def __init__(self, kit, robot_attached, pin, direction = 1, home_offset = 0, standing_default = 0, sitting_default = 0, rolling_default = 0, angle = 0, min_angle=-120, max_angle=120):
        self.servo_controller = kit
        self.robot_attached = robot_attached
        self.pin = pin
        self.direction = direction                  # direction the positive roation is
        self.home_offset = home_offset              # offset of the servo from zero
        self.standing_default = standing_default    # relative standing default position
        self.sitting_default = sitting_default      # relative sitting default position
        self.rolling_default = rolling_default      # relative rolling default position
        self.angle = angle                          # the relative angle of the servo in degrees
        self.abs_angle = angle                      # the absolute angle of the servo in degrees
        self.min_angle = min_angle                  # minimum absolute angle
        self.max_angle = max_angle

    def set_standing_default(self):
        self.angle = self.standing_default
        self.set_angle(self.angle)

    def set_sitting_default(self):
        self.angle = self.sitting_default
        self.set_angle()

    def set_rolling_default(self):
        self.angle = self.rolling_default
        self.set_angle()

    def set_home_default(self):
        self.angle = 0
        self.set_angle()

    def set_angle(self, angle = None):
        if (angle is None): angle = self.angle

        self.angle = angle
        self.abs_angle = (self.angle * self.direction + self.home_offset)

        self.update()

    def update(self):
        #send to controller on pin self.pin
        #print("setting pin", self.pin, "to", self.abs_angle)
        if (self.robot_attached): self.servo_controller.servo[self.pin].angle = self.abs_angle
        return

    def move_servo(self, angle, duration):
        """
        Smoothly move the servo to the target angle over the given duration.

        Args:
            angle (float): Target angle.
            duration (float): Time in seconds to complete the movement.
        """
        start_angle = self.angle
        target_angle = angle

        # Number of updates (50 Hz)
        steps = max(1, int(duration * 50))
        delay = duration / steps

        for i in range(1, steps + 1):
            interp_angle = start_angle + (target_angle - start_angle) * (i / steps)
            self.set_angle(interp_angle)
            sleep(delay)