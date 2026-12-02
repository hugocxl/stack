from math import cos, radians, sin

from geometry import oval
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, player

DESCRIPTION = "A flat-screen player shows a play symbol in its picture and a raised playback-speed dial set low in its range."


def draw(s):
    g = player(s, 0, 0, 0, 150, 88)
    g.line([(0, 30), (34, 60), (60, 42), (90, 66), (140, 30)], GUIDE)
    g.loop([(56, 30), (56, 54), (78, 42)], BOLD)
    g.line([(4, 8), (100, 8)], DETAIL)
    d = g.at(0, 0, 0).raised(oval(122, 18, 12, 12, 0, 360, 40)[:-1], 4)
    for k in range(7):
        a = radians(210 - 40*k)
        d.line([(122 + 9*cos(a), 18 + 9*sin(a)), (122 + 11*cos(a), 18 + 11*sin(a))], DETAIL)
    a = radians(170)
    d.line([(122, 18), (122 + 9*cos(a), 18 + 9*sin(a))], BOLD)
