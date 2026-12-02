from math import cos, radians, sin

from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, Frame, front, lean, rod, turned

DESCRIPTION = "A photovoltaic panel tilts on its ground frame toward a sun whose rays radiate above it."


def draw(s):
    for x in (6, 124):
        s.box(x - 6, -10, 0, 12, 80, 4, 1)
        rod(s, (x, 4, 4), (x, 4, 52), 2.2)
        rod(s, (x, 60, 4), (x, 60, 18), 2.2)
    p = lean(s, 0, 66, 14, 60)
    p.plate([(0, 0), (130, 0), (130, 80), (0, 80)], 4)
    p.grid(4, 4, 122, 72, 6, 4, DETAIL)
    p.rect(2, 2, 126, 76, 1, EDGE)
    sx, sy, sz = 150, -40, 150
    turned(s, [(.01, -14), (10, -10), (14, 0), (10, 10), (.01, 14)], sx, sy, sz, BOLD)
    f = front(s, sx, sy, sz)
    for k in range(8):
        a = radians(45*k)
        f.line([(20*cos(a), 20*sin(a)), (28*cos(a), 28*sin(a))], BOLD)
