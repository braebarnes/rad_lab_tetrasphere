
led_pins = [13,14,15,16]

base_width = 6.86362
base_height = 5.01285

#all lists are in upper - middle - lower format
servo_pins = [
    1,2,3, #leg 1
    5,6,7, #leg 2
    9,10,11, #leg 3
    13,14,15, #leg 4
]

servo_directions = [
    -1,-1,1, #leg 1
    1,-1,1, #leg 2
    1,-1,1, #leg 3
    -1,-1,1, #leg 4
]

servo_home_offsets = [
    180,155,160, #leg 1
    175,170,175, #leg 2
    140,121,145, #leg 3
    195,150,165, #leg 4
]

servo_standing_defaults = [
    15,45,45, #leg 1
    15,45,45, #leg 2
    -15,45,45, #leg 3
    -15,45,45, #leg 4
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