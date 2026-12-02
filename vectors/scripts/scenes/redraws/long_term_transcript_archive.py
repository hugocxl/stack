from scenes.redraws._s4 import *

DESCRIPTION = "An open archive box holds a row of labelled cassette cases standing on edge behind a filed transcript."


def draw(s):
    fr = open_box(s, 0, 0, 0, 120, 90, 50, 3)
    for i in range(7):
        x = 8 + i*15
        s.box(x, 8, 3, 12, 50, 64, 1.5, BOLD if i == 3 else EDGE)
        sp = F(x, 58, 3)
        rect(s, sp, 2, 40, 8, 16, 1, DETAIL)
    t = F(10, 66, 3)
    slab(s, t, squircle(100, 60, 1), .8)
    lines(s, t, 8, 52, [40, 0, 60, 54], 6)
    fr()
    f = F(0, 90, 0)
    rect(s, f, 40, 30, 40, 12, 3, DETAIL)
    lines(s, f, 46, 36, [28], 0)
