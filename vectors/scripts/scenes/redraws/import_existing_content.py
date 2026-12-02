from scenes.redraws._s4 import *

DESCRIPTION = "A loaded transport tray of files lines up with the matching rails of an open filing drawer."


def draw(s):
    def contents(s, x, y, z, w, d):
        for i in range(3):
            s.box(x + 4, y + 6 + i*9, z, w - 8, 1.6, 18, .5)
    cabinet(s, 0, 0, 80, 64, 110, 3, open_row=1, pull=30, contents=contents)
    x0, y0, z0 = 8, 92, 128
    for dx in (0, 64):
        s.line([(x0 + dx, y0, z0 - 2), (x0 + dx, y0, 62)], GUIDE, dashed=True)
    fr = open_box(s, x0, y0 - 44, z0, 64, 44, 10, 2.5)
    for i in range(4):
        s.box(x0 + 6, y0 - 38 + i*8, z0 + 1, 52, 1.6, 22, .5)
        tab = F(x0 + 10 + (i % 3)*14, y0 - 36.4 + i*8, z0 + 23)
        slab(s, tab, squircle(12, 5, 1), .6)
    fr()
    s.line([(x0 + 64, y0 - 44 + 4, z0 + 10), (x0 + 64, y0 - 4, z0 + 10)], BOLD)
    s.line([(x0, y0, z0 + 10), (x0 + 64, y0, z0 + 10)], BOLD)
