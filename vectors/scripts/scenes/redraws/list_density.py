from scenes.redraws._s4 import *

DESCRIPTION = "A long card tray holds its cards packed tight against the end, a sliding follower block pushed in behind them."


def draw(s):
    fr = open_box(s, 0, 0, 0, 70, 170, 14, 3)
    s.box(33, 4, 1, 4, 162, 2, 1)
    for i in range(12):
        y = 8 + i*4.2
        f = F(6, y, 3)
        slab(s, f, [(0, 0), (58, 0), (58, 26), (0, 26)], .6, EDGE)
    s.box(6, 62, 3, 58, 10, 32, 3, BOLD)
    ff = F(6, 72, 3)
    rect(s, ff, 22, 20, 14, 6, 2, EDGE)
    for k in range(5):
        path(s, G(0, 0, 4), [(20, -90 - k*16), (50, -90 - k*16)], GUIDE) if False else None
    fr()
    arrow2d(s, G(0, 0, 0), [(80, -110), (80, -78)], DETAIL, 6) if False else None
