from math import cos, radians, sin, sqrt

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, rods, turned

DESCRIPTION = "Three pipes, each with its own inline meter, feed one graduated collecting tank."

TANK = (118, 30, 0)
R = 26


def draw(s):
    tx, ty, _ = TANK
    for y in (8, 30, 52):
        wall = tx - sqrt(R*R - (y - ty)**2)
        rods(s, [[(0, y, 14), (wall + 2, y, 14)]], 4.2)
        turned(s, [(5.5, 14), (5.5, 26)], 34, y, 0, steps=1)
        turned(s, [(8, 26), (8, 30)], 34, y, 0, steps=1)
        s.ellipse(34, y, 30, 6.2, 6.2, DETAIL)
        a = radians(-80 if y == 30 else (-20 if y == 8 else 40))
        s.line([(34, y, 30), (34 + 5*cos(a), y + 5*sin(a), 30)], BOLD if y == 30 else DETAIL)
    turned(s, [(R, 0), (R, 52), (R - 3, 56)], tx, ty, 0, steps=2)
    s.ellipse(tx, ty, 56, R - 3, R - 3, EDGE)
    for k in range(6):
        h = 8 + 7*k
        a = radians(60)
        x, y = tx + R*cos(a), ty + R*sin(a)
        s.line([(x, y, h), (x - 4*cos(a), y + 4*sin(radians(-30)), h)][:1] + [(x + 5, y - 2.9, h)], DETAIL)
    s.ellipse(tx, ty, 34, R, R, BOLD, -45, 135)
