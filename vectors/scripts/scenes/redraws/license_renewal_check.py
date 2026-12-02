from scenes.redraws._s4 import *

DESCRIPTION = "A professional license card stands in a desk holder while a magnifier is held over its expiry calendar."


def draw(s):
    s.box(0, 0, 0, 120, 30, 10, 4)
    s.box(0, 22, 10, 120, 4, 8, 1)
    c = F(4, 20, 8)
    slab(s, c, squircle(112, 72, 5), 2)
    rect(s, c, 8, 22, 30, 38, 2, DETAIL)
    person_mark(s, c, 23, 38, 18, DETAIL)
    lines(s, c, 46, 58, [50, 36], 7, EDGE)
    for r in range(2):
        for k in range(5):
            rect(s, c, 46 + k*11, 14 + r*10, 8, 7, 1, BOLD if (k, r) == (3, 0) else DETAIL)
    magnifier(s, 80, 40, 40, 20, 30, BOLD)
