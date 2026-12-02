from scenes.redraws._s4 import *

DESCRIPTION = "A pair of safety goggles with a wraparound strap stands beside a stoppered conical flask."


def draw(s):
    turned(s, [(26, 0), (27, 3), (24, 14), (9, 40), (6, 46), (6, 58)], 0, 0, 0, steps=3)
    s.disk(0, 0, 58, 7, 7, 8)
    s.line([(a, b, 14) for a, b in oval(0, 0, 24, 24, -45, 135, 30)], DETAIL)
    s.line([(a, b, 7) for a, b in oval(0, 0, 26.5, 26.5, -45, 135, 30)], GUIDE)
    x, y = 50, 70
    s.tube([(x + 2, y - 2, 30), (x + 2, y - 40, 30), (x + 96, y - 40, 30), (x + 96, y - 2, 30)], 2.4)
    g = F(x, y, 12)
    out = [(0, 8), (6, 0), (36, 0), (44, 8), (52, 8), (60, 0), (90, 0), (98, 8), (98, 30), (90, 38), (8, 38), (0, 30)]
    slab(s, g, smooth(out, 3, closed=True), 8, BOLD)
    for u in (22, 76):
        rect(s, g, u - 16, 7, 32, 24, 9, EDGE)
    for u in (10, 88):
        for k in range(3):
            circle(s, g, u, 32 - k*5, 1, DETAIL)
