from scenes.redraws._s4 import *

DESCRIPTION = "A rotary card file has its cards fanned around the axle, one earlier card flipped forward and open."


def draw(s):
    rolodex(s, 0, 0, 96, 10, 50, 11, flipped=4)
