from scenes.redraws._s4 import *

DESCRIPTION = "A landscape print carries a raised wax seal stamped with a star, its two ribbon tails beneath."


def draw(s):
    p = sheet(s, 0, 0, 0, 132, 92, fold=0, depth=1.6)
    rect(s, p, 6, 6, 120, 80, 2, DETAIL)
    photo(s, p, 12, 26, 108, 54, DETAIL)
    lines(s, p, 12, 16, [40, 0], 6)
    g = G(0, 92, 1.6)
    for a, b in (((96, 10), (88, -6)), ((106, 10), (114, -6))):
        u, v = a
        u2, v2 = b
        slab(s, g, [(u - 4, v), (u + 4, v), (u2 + 4, v2), (u2, v2 + 4), (u2 - 4, v2)], .8)
    s.disk(101 + 0, 92 - 20, 1.6, 20, 20, 6, BOLD)
    top = G(101, 92 - 20, 7.6)
    circle(s, top, 0, 0, 15, DETAIL)
    star(s, top, 0, 0, 10, BOLD)
