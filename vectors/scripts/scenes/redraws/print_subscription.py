from math import cos, radians, sin
from geometry import EDGE
from scenes.redraws._s6 import badge, picture, slab

DESCRIPTION = "A stack of monthly magazine issues is tied with string, the top cover showing, beside a renewal badge."


def draw(s):
    for k in range(5):
        c = slab(s, k % 2*2, -k % 3*1.5, k*3.2, 70, 92, 3, 1)
    picture(c, 8, 8, 54, 50)
    c.rows(8, 76, (40, 30), 6)
    zt = 16
    s.line([(35, -2, 0), (35, -2, zt), (35, 96, zt), (35, 96, 0)], EDGE)
    s.line([(-2, 46, 0), (-2, 46, zt), (74, 46, zt), (74, 46, 0)], EDGE)
    s.line([(35 + 4*cos(radians(a)), 46 + 4*sin(radians(a)), zt + .1) for a in range(0, 361, 20)], EDGE)
    badge(s, "refresh", 92, 100, 16, 13)
