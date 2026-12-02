from scenes.redraws._s4 import *

DESCRIPTION = "A circuit board is clamped in a bed-of-nails test fixture, its probe plate lowered on spring pins and one status light lit."


def draw(s):
    s.box(0, 0, 0, 150, 100, 16, 5)
    for x, y in ((8, 8), (134, 8), (8, 84), (134, 84)):
        s.box(x, y, 16, 8, 8, 52, 1)
    b = G(20, 90, 16)
    s.box(20, 10, 16, 110, 80, 3, 2)
    bt = G(20, 90, 19)
    for (u, v, w, d) in ((10, 40, 30, 24), (50, 46, 22, 18), (82, 20, 18, 30), (14, 10, 26, 14)):
        s.box(20 + u, 90 - v - d, 19, w, d, 4, 1.5)
    for k in range(10):
        path(s, bt, [(50 + k*2.5, 10), (50 + k*2.5, 34)], GUIDE)
    s.box(4, 4, 62, 142, 92, 6, 4)
    for x in (30, 60, 90, 120):
        for y in (25, 55, 80):
            s.tube([(x, y, 62), (x, y, 26)], .9)
    s.box(4, 4, 62, 142, 92, 6, 4)
    s.disk(130, 96, 6, 4, 4, 1)
    circle(s, F(0, 100, 0), 132, 8, 3.6, BOLD)
    circle(s, F(0, 100, 0), 118, 8, 3.6, DETAIL)
    rect(s, F(0, 100, 0), 10, 5, 40, 6, 2, DETAIL)
    s.tube([(150, 50, 10), (170, 50, 10), (180, 40, 0)], 2.2)
