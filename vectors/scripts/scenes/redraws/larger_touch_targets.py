from scenes.redraws._s4 import *

DESCRIPTION = "A compact control pad carries four oversized, widely spaced touch plates, one pressed down."


def draw(s):
    s.box(0, 0, 0, 140, 140, 14, 10)
    for c in range(2):
        for r in range(2):
            x, y = 14 + c*62, 14 + r*62
            down = (c, r) == (1, 1)
            s.box(x, y, 14, 50, 50, 3 if down else 8, 8, BOLD if down else EDGE)
            t = G(x, y + 50, 17 if down else 22)
            rect(s, t, 8, 8, 34, 34, 6, DETAIL if not down else EDGE)
    circle(s, F(0, 140, 0), 128, 7, 2, EDGE)
