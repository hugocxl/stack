from math import cos, radians, sin

from geometry import BOLD, DETAIL
from scenes.redraws._w4 import Surface

def folded_map(s):
    panels = []
    folds = ((0, 0), (31, 13), (61, -3), (93, 10))
    c, q = cos(radians(-26)), sin(radians(-26))
    for (u0, y0), (u1, y1) in zip(folds, folds[1:]):
        def place(u, z, u0=u0, u1=u1, y0=y0, y1=y1):
            y = y0 + (u - u0) * (y1 - y0) / (u1 - u0)
            return u*c - y*q, u*q + y*c, z

        panel = Surface(s, place)
        panel.slab([(u0, 3), (u1, 3), (u1, 67), (u0, 67)], 3)
        panels.append(panel)
    return panels


# Redrawn as a true isometric drawing.
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, side, slab

DESCRIPTION = "A data-centre floor plate holds three server racks in separate zones, the newest region's rack in bold."


def rack(s, x, y, ink=EDGE):
    block(s, x, y, 4, 24, 30, 64, 1, ink)
    f = front(s, x, y + 30, 4)
    for j in range(8):
        f.box(3, 6 + j*7, 18, 5, .5, DETAIL)
        f.oval(17, 8.5 + j*7, .8, .8, ink)
    sd = side(s, x + 24, y + 30, 4)
    for j in range(10):
        sd.line([(4, 8 + j*5), (26, 8 + j*5)], DETAIL)


def draw(s):
    g = slab(s, 0, 0, 0, 170, 130, 4, 3)
    g.line([(86, 0), (86, 130)], DETAIL, dashed=True)
    g.line([(0, 66), (86, 66)], DETAIL, dashed=True)
    rack(s, 30, 14)
    rack(s, 120, 30, BOLD)
    rack(s, 30, 84)
