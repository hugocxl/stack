from scenes.redraws._s4 import *

DESCRIPTION = "Three design layers float in an exploded stack, the middle one pinned in place by a padlocked post through its corner."


def draw(s):
    W, D = 120, 90
    for i, z in enumerate((0, 32, 64)):
        ink = BOLD if i == 1 else EDGE
        if i == 2:
            s.tube([(W - 10, D - 10, 0), (W - 10, D - 10, 76)], 2.6)
        s.box(0, 0, z, W, D, 4, 6, ink)
        t = G(0, D, z + 4)
        if i == 0:
            rect(s, t, 12, 12, 96, 66, 3, GUIDE, dashed=True)
        elif i == 1:
            photo(s, t, 30, 14, 76, 52, DETAIL)
            for u, v in ((30, 14), (106, 14), (106, 66), (30, 66)):
                rect(s, t, u - 2.5, v - 2.5, 5, 5, 1, EDGE)
        else:
            lines(s, t, 30, 70, [60, 40], 8, DETAIL)
    padlock(s, W - 22, D + 12, 40, 30, 24, 8, ink=BOLD)
