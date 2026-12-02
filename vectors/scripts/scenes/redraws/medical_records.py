from scenes.redraws._s4 import *

DESCRIPTION = "A medical file folder with shaped dividers stands partly open inside a clear privacy sleeve, a cross on its cover."


def draw(s):
    s.box(-6, -4, 0, 132, 26, 4, 2)
    back = F(0, 0, 4)
    slab(s, back, [(0, 0), (120, 0), (120, 100), (40, 100), (36, 108), (6, 108), (0, 100)], 2)
    for i in range(3):
        d = F(4, 3 + i*3, 4)
        t0 = 30 + i*28
        slab(s, d, [(0, 0), (112, 0), (112, 88), (t0 + 24, 88), (t0 + 22, 96), (t0 + 2, 96), (t0, 88), (0, 88)], .6,
             BOLD if i == 1 else EDGE)
    cov = lean(0, 16, 4, -12)
    slab(s, cov, squircle(120, 86, 3), 2)
    cross(s, cov, 60, 46, 14, BOLD)
    sl = F(-4, 22, 4)
    rect(s, sl, 0, 0, 128, 112, 3, GUIDE)
    path(s, sl, [(6, 104), (30, 80)], GUIDE)
