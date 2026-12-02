from scenes.redraws._s4 import *
from scenes.redraws._sf import currency

DESCRIPTION = "Two shelf price plates stand side by side in clip stands, one marked with a dollar and one with a euro."


def draw(s):
    for i, (x, mark_) in enumerate(((0, "$"), (90, "€"))):
        ink = BOLD if i == 1 else EDGE
        s.box(x, 0, 0, 70, 30, 6, 3)
        s.box(x + 30, 12, 6, 10, 6, 8, 2)
        c = lean(x, 14, 12, 10)
        slab(s, c, squircle(70, 54, 4), 2, ink)
        currency(s, lambda u, v, c=c: c(u + 18, v + 30), 9, BOLD if i == 1 else EDGE, mark_)
        lines(s, c, 34, 38, [26, 18], 7, EDGE)
        lines(s, c, 8, 12, [54], 0, DETAIL)
        barcode(s, c, 36, 8, 26, 8, DETAIL)
