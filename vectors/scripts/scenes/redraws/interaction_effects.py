from scenes.redraws._s4 import *

DESCRIPTION = "A bench oscilloscope shows two response traces crossing on its graticule, one drawn bold."


def draw(s):
    scr = scope(s, 0, 0, 130, 70, 84)
    path(s, scr, smooth([(4, 10), (24, 18), (44, 30), (62, 48), (70, 54)], 4), BOLD)
    path(s, scr, smooth([(4, 46), (24, 40), (44, 32), (62, 22), (70, 18)], 4), EDGE)
    circle(s, scr, 40, 31, 2.6, EDGE)
