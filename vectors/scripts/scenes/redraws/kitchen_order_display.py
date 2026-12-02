from scenes.redraws._s4 import *

DESCRIPTION = "Order tickets hang clipped along a kitchen ticket rail above the pass shelf, the newest ticket in bold."


def draw(s):
    s.box(0, 0, 0, 200, 8, 120, 2)
    s.box(0, 8, 92, 200, 10, 8, 2)
    rail = F(0, 18, 92)
    path(s, rail, [(4, 4), (196, 4)], DETAIL)
    for i in range(5):
        x = 10 + i*38
        ink = BOLD if i == 4 else EDGE
        h = 58 - (i % 2)*10
        t = F(x, 19, 96 - h)
        slab(s, t, [(0, 0), (30, 0), (30, h)] + [(30 - k*3.75, h + (2 if k % 2 else 0)) for k in range(9)], .6, ink)
        s.box(x + 11, 18, 92, 8, 4, 8, 3, ink)
        lines(s, t, 4, h - 10, [14, 22, 18, 20, 12], 6.5, DETAIL)
        path(s, t, [(4, 8), (26, 8)], EDGE if i == 4 else DETAIL)
    s.box(0, 8, 0, 200, 70, 26, 3)
    top = G(0, 78, 26)
    for k in range(4):
        rect(s, top, 10 + k*48, 12, 40, 44, 3, GUIDE)
    s.box(110, 30, 26, 40, 30, 10, 4)
    s.ellipse(130, 45, 36, 14, 10, DETAIL)
