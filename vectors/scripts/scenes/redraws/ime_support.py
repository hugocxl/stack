from scenes.redraws._s4 import *

DESCRIPTION = "A slim candidate strip stands behind a keyboard, one of its composed characters picked out above the keys."


def draw(s):
    f = lean(6, 0, 0, 10)
    s.box(10, -14, 0, 150, 14, 4, 2)
    slab(s, f, squircle(150, 34, 4), 4)
    for i in range(4):
        u = 8 + i*35
        ink = BOLD if i == 1 else DETAIL
        rect(s, f, u, 7, 30, 20, 2, ink)
        path(s, f, [(u + 8, 21), (u + 22, 21)], ink)
        path(s, f, [(u + 15, 24), (u + 15, 11), (u + 10, 14)], ink)
        path(s, f, [(u + 9, 17), (u + 22, 13)], ink)
    keyboard(s, 0, 12, 0, 12, 4, 11, 2.4, bold=((5, 3),), wide={(3, 3): 5})
