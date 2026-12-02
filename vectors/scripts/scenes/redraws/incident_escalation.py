from scenes.redraws._s4 import *

DESCRIPTION = "A three-tier signal tower stands on its base with the top lamp lit, an upward arrow marked beside it."


def draw(s):
    base = stack_light(s, 0, 0, 0, 3, lit=2, r=16, h=20)
    at = F(0, 0, base + 2*20 + 10)
    for a in (-30, 0, 30):
        path(s, at, [(26*cos(radians(90 + a + 60)) * 0 + 26*sin(radians(a)), 18 + 8*cos(radians(a))),
                     (36*sin(radians(a)), 26 + 10*cos(radians(a)))], BOLD)
    arrow2d(s, F(34, 0, 0), [(0, 36), (0, 78)], EDGE, 6)
