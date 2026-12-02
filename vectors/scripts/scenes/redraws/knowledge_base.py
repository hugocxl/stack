from scenes.redraws._s4 import *

DESCRIPTION = "A library card catalogue has its middle drawer pulled out toward the reader, full of tabbed index cards."


def draw(s):
    def contents(s, x, y, z, w, d):
        s.tube([(x + w/2, y - 2, z + 6), (x + w/2, y + d, z + 6)], 1.2)
        for i in range(9):
            at = F(x + 3, y + 4 + i*(d - 8)/8, z)
            t0 = 4 + (i % 3)*(w - 26)/2
            ink = BOLD if i == 6 else EDGE
            hgt = 24 + (8 if i == 6 else 0)
            slab(s, at, [(0, 0), (w - 6, 0), (w - 6, hgt), (t0 + 16, hgt), (t0 + 14, hgt + 6), (t0 + 2, hgt + 6), (t0, hgt), (0, hgt)], .6, ink)
    s.box(-4, -4, 0, 108, 72, 6, 2)
    cabinet(s, 0, 0, 100, 64, 120, 4, open_row=1, pull=50, contents=contents, handle="label", z=6)
    fr = F(0, 64, 6)
    for i in range(4):
        if i != 1:
            v = 3 + i*(120 - 15)/4
            circle(s, fr, 50, v + 8, 2.4, EDGE)
