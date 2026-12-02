from scenes.redraws._s4 import *

DESCRIPTION = "A monitor plays a picture with a bold two-line caption strip across the bottom of the image."


def draw(s):
    scr = monitor(s, 0, 0, 140, 90, 6, 26)
    photo(s, scr, 6, 30, 120, 44, DETAIL)
    rect(s, scr, 16, 6, 100, 20, 3, BOLD)
    lines(s, scr, 24, 19, [70, 52], 7, EDGE)
