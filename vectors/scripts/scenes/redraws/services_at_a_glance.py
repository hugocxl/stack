from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, lean

DESCRIPTION = "A tabletop tent menu stands on its two leaning faces, listing three service entries with wrench, headset and cloud marks."


def draw(s):
    t = radians(18)
    h = 110
    back = Frame(s, (0, -2*h*sin(t), 0), (1, 0, 0), (0, sin(t), cos(t)))
    back.plate([(0, 0), (90, 0), (90, h), (0, h)], 1.4)
    f = lean(s, 0, 0, 0, 18)
    f.plate([(0, 0), (90, 0), (90, h), (0, h)], 1.4)
    f.rect(8, 92, 50, 8, 1.5, EDGE)
    marks = [
        [(10, 70), (13, 67), (24, 78), (27, 76), (30, 81), (27, 84), (25, 82), (23, 85), (26, 87), (22, 87), (20, 84), (21, 80), (10, 70)],
        None, None]
    for i in range(3):
        v = 76 - i*26
        ink = BOLD if i == 1 else EDGE
        if i == 0:
            f.loop([(x, y + v - 76) for x, y in marks[0]], ink)
        elif i == 1:
            from scenes.redraws._s8 import arc_pts
            f.line(arc_pts(20, v - 2, 8, 0, 180, 14), ink)
            f.rect(10, v - 6, 4, 7, 1, ink)
            f.rect(26, v - 6, 4, 7, 1, ink)
        else:
            f.loop([(12, v - 4), (30, v - 4), (32, v), (28, v + 4), (24, v + 7), (18, v + 6), (14, v + 3), (11, v)], ink)
        f.rules(40, v + 3, [40, 30], 6, DETAIL)
