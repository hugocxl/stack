from scenes.redraws._kit import _screen
from scenes.redraws._sf import lip, turned
from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE

DESCRIPTION = "A turned hourglass between three posts shows its remaining sand as a bold level in the upper bulb and a thin stream falling into the lower one."

TOP = 112


def draw(s):
    from math import cos, radians, sin
    turned(s, [(30, 0), (30, 7)], steps=1)
    s.tube([(24*cos(radians(225)), 24*sin(radians(225)), 7), (24*cos(radians(225)), 24*sin(radians(225)), TOP)], 2, EDGE)
    turned(s, [(.5, 7), (15, 9), (18, 20), (16, 36), (6, 54), (2.4, 59.5), (6, 65), (16, 83), (18, 99), (15, 110), (.5, TOP)], steps=5)
    lip(s, 0, 0, 76, 11.5, BOLD, -35, 125)
    lip(s, 0, 0, 30, 15, DETAIL, -30, 120)
    lip(s, 0, 0, 16, 16, DETAIL, -30, 120)
    s.line([(0, 0, 57), (0, 0, 18)], DETAIL)
    turned(s, [(30, TOP), (30, TOP + 7)], steps=1)
    for a in (120, 330):
        s.tube([(24*cos(radians(a)), 24*sin(radians(a)), 7), (24*cos(radians(a)), 24*sin(radians(a)), TOP)], 2, EDGE)
