from scenes.redraws._s4 import *

DESCRIPTION = "Three narrow paper rolls on a rack feed their record strips down through separate ports into one collecting spool box."


def draw(s):
    for x in (-6, 144):
        s.box(x, 22, 0, 6, 8, 110, 1)
    s.tube([(-6, 26, 104), (150, 26, 104)], 1.6)
    s.box(0, 0, 0, 144, 70, 48, 6)
    top = G(0, 70, 48)
    for i in range(3):
        x = 16 + i*42
        rect(s, top, x - 2, 40, 30, 5, 2, EDGE)
    for i in range(3):
        x = 16 + i*42
        ink = BOLD if i == 1 else EDGE
        st = F(x, 28, 48)
        slab(s, st, [(0, 0), (26, 0), (26, 46), (0, 46)], .5, ink)
        for k in range(1, 5):
            path(s, st, [(5, k*9), (5 + 8 + (k*7) % 12, k*9)], DETAIL)
        paper_roll(s, x, 26, 94, 10, 26, ink)
    f = F(0, 70, 0)
    slab(s, F(0, 80, 0), oval(72, 24, 18, 18, count=60)[:-1], 10)
    circle(s, F(0, 80, 0), 72, 24, 7, DETAIL)
    circle(s, F(0, 80, 0), 72, 24, 13, GUIDE)
