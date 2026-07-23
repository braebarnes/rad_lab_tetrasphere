class Servo:
    def __init__(self, pin, direction = 1, home_offset = 0, standing_default = 0, sitting_default = 0, rolling_default = 0, angle = 0, min_angle=-120, max_angle=120):
        self.pin = pin
        self.direction = direction                  # direction the positive roation is
        self.home_offset = home_offset              # offset of the servo from zero
        self.standing_default = standing_default    # relative standing default position
        self.sitting_default = sitting_default      # relative sitting default position
        self.rolling_default = rolling_default      # relative rolling default position
        self.angle = angle                          # the relative angle of the servo
        self.min_angle = min_angle                  # minimum absolute angle
        self.max_angle = max_angle

    def set_angle(self, angle):
        """Set the servo angle (in degrees)."""
        if angle < self.min_angle or angle > self.max_angle:
            raise ValueError(f"Angle must be between {self.min_angle} and {self.max_angle}")
        self.angle = angle

    def get_angle(self):
        """Get the current servo angle."""
        return self.angle

    def set_standing_default(self):
        self.angle = self.standing_default
        self.update()

    def set_sitting_default(self):
        self.angle = self.sitting_default
        self.update()

    def set_rolling_default(self):
        self.angle = self.rolling_default
        self.update()

    def update(self):
        set_angle = (self.angle + self.home_offset) * self.direction
        #send to controller on pin self.pin
        return