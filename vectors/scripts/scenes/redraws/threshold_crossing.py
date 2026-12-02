from math import cos, pi, sin

from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, rod, turned

DESCRIPTION = "A ball follows a dashed arc over the bar of a freestanding hurdle and lands beyond it."


def draw(s):
    y = 0
    for x in (0, 70):
        s.box(x - 8, y - 14, 0, 16, 28, 3, 2)
        rod(s, (x, y, 3), (x, y, 46), 2)
    rod(s, (-3, y, 44), (73, y, 44), 2.6, BOLD)
    s.line([(-50, y, 0), (130, y, 0)], GUIDE, dashed=True)
    path = [(-40 + 130*t, y + 10, 4 + 80*sin(pi*t)) for t in [i/40 for i in range(41)]]
    s.line(path[3:21], DETAIL, dashed=True)
    s.line(path[29:38], DETAIL, dashed=True)
    bx, bz = -40 + 130*.6, 4 + 80*sin(pi*.6)
    turned(s, [(.01, -10), (7.1, -7.1), (10, 0), (7.1, 7.1), (.01, 10)], bx, y + 10, bz, BOLD)
