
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
    1,-1,1, #leg 1
    1,-1,1, #leg 2
    1,-1,1, #leg 3
    -1,-1,1, #leg 4
]

servo_home_offsets = [
    94,170,150, #leg 1
    175,185,165, #leg 2
    140,126,135, #leg 3
    195,155,160, #leg 4
]

servo_standing_defaults = [
    15,60,55, #leg 1
    15,60,55, #leg 2
    -15,50,55, #leg 3
    -15,50,55, #leg 4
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