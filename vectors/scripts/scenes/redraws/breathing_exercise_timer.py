from math import cos, radians, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, tube, turned

DESCRIPTION = "An hourglass breathing timer stands between turned end caps and posts, sand mid-flow and a broad wave ring around its upper bulb."


def draw(s):
    turned(s, [(30, 0), (30, 6)], steps=1)
    for a in (45, 165, 285):
        tube(s, [(24*cos(radians(a)), 24*sin(radians(a)), 6), (24*cos(radians(a)), 24*sin(radians(a)), 94)], 2)
    turned(s, [(18, 6), (20, 12), (20, 26), (10, 42), (3, 50), (10, 58), (20, 74), (20, 88), (18, 94)], steps=4)
    turned(s, [(14, 6), (14, 14), (8, 24), (.1, 26)], steps=3)
    s.line([(0, 0, 26), (0, 0, 50)], DETAIL)
    for z, r in ((76, 20.2), (80, 19.8)):
        s.ellipse(0, 0, z, r, r, BOLD if z == 76 else DETAIL, -45, 135)
    turned(s, [(30, 94), (30, 100)], steps=1)
    s.ellipse(0, 0, 100, 30, 30, EDGE)
