from scenes.redraws._s4 import *

DESCRIPTION = "An invitation card rises out of the folds of an open envelope, an arrow lifting it on its way."


def draw(s):
    pocket, _ = envelope(s, 0, 0, 0, 120, 74, True, None)
    c = F(14, 4, 70)
    slab(s, c, squircle(92, 58, 3), 1.2, BOLD)
    star(s, c, 46, 44, 5, EDGE)
    lines(s, c, 18, 32, [56, 40], 7)
    for u in (24, 96):
        s.line([(14 + u - 14, 4, 66), (14 + u - 14, 4, 60)], GUIDE)
    arrow2d(s, F(0, 4, 0), [(132, 84), (132, 122)], EDGE, 6)
