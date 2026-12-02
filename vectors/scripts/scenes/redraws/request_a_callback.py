from math import cos, radians, sin

from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import badge
from scenes.redraws._s2 import Plane, plate, rrect

DESCRIPTION = "A desk telephone with a sloped keypad and display has its handset resting in the cradle, a return badge asking for a call back."


def draw(s):
    s.box(0, 0, 0, 92, 64, 10, 5)
    a = radians(14)
    top = Plane((34, 62, 10), (1, 0, 0), (0, -cos(a), sin(a)), (0, sin(a), cos(a)))
    plate(s, top, 0, 0, 54, 58, 4, 3)
    for c in range(3):
        for r in range(4):
            p = top.at(6 + c*13, 6 + r*9)
            s.box(p[0], p[1] - 6, p[2] - .5, 9, 6, 2.2, 1.2, BOLD if (c, r) == (2, 0) else DETAIL)
    rrect(s, top, 6, 44, 42, 9, 1.5, EDGE)
    # Cradle and handset along y on the left.
    s.box(4, 2, 10, 26, 60, 4, 2)
    s.box(6, 4, 14, 22, 12, 9, 4)
    s.box(6, 48, 14, 22, 12, 9, 4)
    s.tube([(17, 14, 22), (17, 50, 22)], 4.5)
    s.box(6, 44, 14, 22, 14, 9, 4)
    s.line([(4, 50, 4), (-10, 60, 3), (-12, 74, 1), (-4, 84, 0)], DETAIL)
    badge(s, "back", 96, 30, 40, 12)
