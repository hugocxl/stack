from scenes.redraws._s4 import *

DESCRIPTION = "Three stacks of square building tiles stand on a pallet, a counting tag hung on the front stack."


def draw(s):
    s.box(0, 0, 0, 140, 100, 4, 1)
    for x in (4, 64, 124):
        s.box(x, 0, 4, 12, 100, 8, 1)
    s.box(0, 0, 12, 140, 100, 3, 1)
    for (x, y, n) in ((6, 6, 9), (72, 6, 6), (6, 54, 7), (72, 54, 4)):
        for k in range(n):
            s.box(x, y, 15 + k*5, 60, 42, 5, 1)
    s.line([(66, 96, 15 + 7*5), (60, 104, 30)], DETAIL)
    t = tag(s, F(36, 104, 6), 40, 22, 1.2, BOLD)
    for k in range(4):
        path(s, t, [(14 + k*4, 6), (14 + k*4, 16)], EDGE)
    path(s, t, [(12, 4), (30, 18)], EDGE)
