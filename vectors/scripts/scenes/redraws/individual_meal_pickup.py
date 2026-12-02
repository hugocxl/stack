from scenes.redraws._s4 import *

DESCRIPTION = "A single paper takeaway bag with gusseted sides, a rolled top and a stapled order slip waits on a pickup counter."


def draw(s):
    s.box(-14, -6, 0, 104, 66, 8, 3)
    x, y, w, d, h = 6, 8, 64, 42, 76
    z = 8
    s.box(x, y, z, w, d, h, 1)
    side = R(x + w, y + d, z)
    path(s, side, [(0, h - 2), (d/2, h - 16), (d, h - 2)], DETAIL)
    path(s, side, [(d/2, h - 16), (d/2, 6)], DETAIL)
    path(s, side, [(0, 6), (d/2, 14), (d, 6)], GUIDE)
    f = F(x, y + d, z)
    path(s, f, [(0, 8), (w, 8)], GUIDE)
    s.box(x - 1, y + d/2 - 4, z + h, w + 2, 8, 9, 2)
    s.box(x - 1, y + d/2 - 3, z + h + 9, w + 2, 6, 4, 3)
    sl = F(x + 34, y + d + .8, z + h - 44)
    slab(s, sl, [(0, 0), (22, 0), (22, 50), (0, 50)], .6, BOLD)
    lines(s, sl, 4, 38, [14, 10, 12, 8], 6)
    s.line([sl(7, 46), sl(15, 46)], EDGE)
    path(s, sl, [(0, 0), (3, 2), (6, 0), (9, 2), (12, 0), (15, 2), (18, 0), (22, 2)], DETAIL)
    path(s, f, [(8, 30), (26, 30)], DETAIL)
    path(s, f, [(8, 24), (20, 24)], DETAIL)
