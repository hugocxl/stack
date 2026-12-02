from scenes.redraws._s4 import *

DESCRIPTION = "A control box with three faders sits under a small preview screen whose sample card corner follows the raised fader."


def draw(s):
    s.box(0, 0, 0, 150, 90, 16, 5)
    t = G(0, 90, 16)
    for i, pos in enumerate((20, 52, 34)):
        u = 20 + i*26
        rect(s, t, u - 2, 10, 4, 66, 2, DETAIL)
        for k in range(7):
            path(s, t, [(u + 5, 12 + k*10), (u + 9, 12 + k*10)], GUIDE)
        s.box(u - 7, 90 - 10 - pos - 6, 16, 14, 12, 7, 2, BOLD if i == 1 else EDGE)
    s.box(96, 10, 16, 46, 8, 56, 3)
    sc = F(96, 18, 16)
    rect(s, sc, 5, 8, 36, 42, 2, EDGE)
    rect(s, sc, 11, 16, 24, 26, 8, BOLD)
    lines(s, sc, 15, 30, [14, 10], 5)
