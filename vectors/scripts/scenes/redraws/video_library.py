from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, cylinder

DESCRIPTION = "Three film reels lie stacked beside a fourth on the shelf, its spokes and wound film showing, the top reel bold."


def reel(s, x, y, z, ink):
    cylinder(s, x, y, z, 40, 3, ink)
    cylinder(s, x, y, z + 3, 30, 8)
    cylinder(s, x, y, z + 11, 40, 3, ink)
    s.ellipse(x, y, z + 14, 6, 6, EDGE)
    from math import cos, radians, sin
    for k in range(3):
        a = radians(90 + 120*k)
        s.ellipse(x + 20*cos(a), y + 20*sin(a), z + 14, 8, 8, DETAIL)


def draw(s):
    reel(s, 100, -10, 0, EDGE)
    for k in range(3):
        reel(s, 0, 30, k*14, BOLD if k == 2 else EDGE)
