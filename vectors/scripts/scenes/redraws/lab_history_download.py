from scenes.redraws._s4 import *

DESCRIPTION = "A cryogenic sample box with its lid raised holds a full grid of capped vials, one lifted out for export, with a download badge."


def draw(s):
    lid = lean(0, 0, 22, 18)
    slab(s, lid, squircle(110, 30, 3), 3)
    fr = open_box(s, 0, 0, 0, 110, 110, 22, 3)
    for r in range(6):
        for c in range(6):
            x, y = 12 + c*17, 12 + r*17
            if (c, r) == (3, 4):
                s.ellipse(x, y, 4, 6, 6, GUIDE)
                continue
            s.disk(x, y, 1, 6.5, 6.5, 16 + (r % 2), EDGE)
            s.ellipse(x, y, 17 + (r % 2), 3, 3, DETAIL)
    fr()
    x, y = 12 + 3*17, 12 + 4*17
    vial(s, x, y, 46, 6, 34, .5, BOLD)
    s.line([(x, y, 20), (x, y, 44)], GUIDE, dashed=True)
    badge(s, "down", 124, 114, 18, 13)
