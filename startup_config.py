#all lists are in upper - middle - lower format

led_pins = [13,14,15,16]

base_width = 6.86362
base_height = 5.01285

servo_pins = [
    1,2,3, #leg 1
    4,5,6, #leg 2
    7,8,9, #leg 3
    10,11,12, #leg 4
]

servo_directions = [
    1,1,1, #leg 1
    1,1,1, #leg 2
    1,1,1, #leg 3
    1,1,1, #leg 4
]

servo_home_offsets = [
    0,0,0, #leg 1
    0,0,0, #leg 2
    0,0,0, #leg 3
    0,0,0, #leg 4
]

servo_standing_defaults = [
    15,45,45, #leg 1
    -15,45,45, #leg 2
    -15,45,45, #leg 3
    15,45,45, #leg 4
]

servo_sitting_defaults = [
    0,0,0, #leg 0
    0,0,0, #leg 2
    0,0,0, #leg 3
    0,0,0, #leg 4
]

servo_rolling_defaults = [
    0,0,0, #leg 0
    0,0,0, #leg 2
    0,0,0, #leg 3
    0,0,0, #leg 4
]