from scenes.redraws._s4 import *

DESCRIPTION = "In an archive box of upright files, one folder is held by a strap clipped through its notch and closed with a small padlock."


def draw(s):
    fr = open_box(s, 0, 0, 0, 120, 90, 50, 3)
    for i in range(6):
        y = 8 + i*13
        ink = BOLD if i == 3 else EDGE
        f = F(6, y, 3)
        t0 = 6 + (i % 3)*30
        slab(s, f, [(0, 0), (108, 0), (108, 56), (t0 + 30, 56), (t0 + 28, 62), (t0 + 2, 62), (t0, 56), (0, 56)], 1.4, ink)
    fr()
    s.box(-1, 87, 30, 122, 4, 8, 2, BOLD)
    s.line([(52, 47, 59), (52, 47, 74), (60, 47, 74)], BOLD)
    padlock(s, 46, 96, 18, 22, 18, 6, ink=BOLD)
    f = F(0, 90, 0)
    rect(s, f, 40, 34, 40, 10, 3, DETAIL)
