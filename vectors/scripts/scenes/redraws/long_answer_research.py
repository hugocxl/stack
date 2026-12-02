from scenes.redraws._s4 import *

DESCRIPTION = "A stack of three thick research volumes bristles with sticky tabs, a magnifier standing in front."


def draw(s):
    for i, (w, d, h) in enumerate(((120, 86, 20), (110, 80, 16), (116, 84, 22))):
        z = (0, 20, 36)[i]
        x = (0, 6, 2)[i]
        y = (0, 2, 0)[i]
        book_closed(s, x, y, z, w, d, h)
        for k in range(3):
            tab = F(x + 14 + k*26 + i*6, y + d + .5, z + h - 8)
            slab(s, tab, [(0, 0), (10, 0), (10, 14), (0, 14)], .4, BOLD if (i, k) == (2, 1) else EDGE)
    cover = G(2, 84, 58)
    rect(s, cover, 20, 40, 76, 28, 2, DETAIL)
    lines(s, cover, 26, 60, [50, 36], 7)
    magnifier(s, 120, 110, 30, 20, 30)
