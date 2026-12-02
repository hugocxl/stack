from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, cyl, turned

DESCRIPTION = "Three graduated cylinders on a lab tray hold different levels, the best-performing channel filled highest."


def cylinder(s, x, y, level, ink):
    cyl(s, x, y, 4, 11, 2.5)
    turned(s, [(8, 0), (8, 56), (9.6, 58), (9.6, 59)], x, y, 6.5, ink)
    s.ellipse(x, y, 65.5, 9.6, 9.6, ink)
    s.ellipse(x, y, 65.5, 8.2, 8.2, DETAIL)
    for k in range(1, 11):
        z = 6.5 + k*5
        a0, a1 = (20, 70) if k % 5 else (5, 85)
        s.line([(x + 8.05*cos(radians(a)), y + 8.05*sin(radians(a)), z) for a in range(a0, a1 + 1, 5)], DETAIL)
    s.ellipse(x, y, 6.5 + level, 8, 8, ink)


def draw(s):
    blk(s, -16, -14, 0, 112, 30, 4, 3)
    for x, level, ink in ((0, 22, EDGE), (40, 46, BOLD), (80, 32, EDGE)):
        cylinder(s, x, 0, level, ink)
