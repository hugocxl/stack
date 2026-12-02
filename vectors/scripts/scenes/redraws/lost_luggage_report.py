from scenes.redraws._s4 import *

DESCRIPTION = "An unclaimed rolling suitcase stands with its handle raised and a luggage tag hanging free, an exclamation badge beside it."


def draw(s):
    for x, y in ((6, 6), (60, 6), (6, 34), (60, 34)):
        s.disk(x, y, 0, 4, 4, 6)
    s.box(0, 0, 6, 66, 40, 96, 8)
    f = F(0, 40, 6)
    for u in (14, 26, 40, 52):
        path(s, f, [(u, 8), (u, 88)], DETAIL)
    side = R(66, 40, 6)
    path(s, side, [(4, 48), (36, 48)], GUIDE)
    for x in (18, 48):
        s.tube([(x, 6, 102), (x, 6, 136)], 2.2)
    s.box(14, 2, 136, 38, 8, 6, 3)
    s.box(24, 34, 102, 18, 6, 6, 3)
    s.line([(33, 41, 104), (33, 41, 80)], DETAIL)
    t = F(22, 42, 44)
    out = [(0, 0), (22, 0), (22, 30), (15, 38), (7, 38), (0, 30)]
    slab(s, t, out, 1.2, BOLD)
    circle(s, t, 11, 31, 2, EDGE)
    lines(s, t, 4, 20, [14, 10, 12], 5, EDGE)
    badge(s, "exclaim", 84, 44, 30, 12)
