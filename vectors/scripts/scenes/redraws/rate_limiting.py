from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import Face, block, hcyl

DESCRIPTION = "A pipe runs through a valve with a hand wheel and a pressure gauge, the gauge needle held at its limit in bold."


def draw(s):
    hcyl(s, -40, 20, 20, 9, 60, "x")
    block(s, 20, 8, 6, 24, 24, 28, 3)
    hcyl(s, 44, 20, 20, 9, 60, "x")
    for x in (18, 44):
        hcyl(s, x, 20, 20, 12, 3, "x")
    s.tube([(32, 20, 34), (32, 20, 48)], 2, EDGE)
    s.ring(32, 20, 48, 16, 16, 3, 3)
    for a in (0, 90, 180, 270):
        s.line([(32, 20, 51), (32 + 13*cos(radians(a)), 20 + 13*sin(radians(a)), 51)], EDGE)
    s.tube([(64, 20, 29), (64, 20, 44)], 2, EDGE)
    hcyl(s, 64, 16, 56, 14, 6, "y")
    f = Face(s, (64, 22, 56), (1, 0, 0), (0, 0, 1))
    f.oval(0, 0, 11, 11, DETAIL)
    for a in range(-30, 211, 30):
        f.line([(8*cos(radians(a)), 8*sin(radians(a))), (10*cos(radians(a)), 10*sin(radians(a)))], DETAIL)
    f.line([(0, 0), (8*cos(radians(-20)), 8*sin(radians(-20)))], BOLD)
    f.line([(10*cos(radians(a)), 10*sin(radians(a))) for a in range(-30, 10, 5)], BOLD)
