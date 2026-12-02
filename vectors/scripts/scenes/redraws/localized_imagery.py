from scenes.redraws._s4 import *

DESCRIPTION = "A double picture frame takes two inserts of equal size, a gate landmark in one and a pyramid in the other."


def draw(s):
    s.box(-6, -14, 0, 172, 22, 4, 2)
    f = F(0, 0, 4)
    slab(s, f, squircle(160, 84, 3), 6)
    for i, u in enumerate((10, 84)):
        rect(s, f, u, 10, 66, 64, 1.5, DETAIL)
        p = F(u + 4, .6, 18)
        slab(s, p, squircle(58, 56, 1), .6, BOLD if i == 0 else EDGE)
        if i == 0:
            path(s, p, [(8, 6), (8, 38)], BOLD)
            path(s, p, [(50, 6), (50, 38)], BOLD)
            path(s, p, [(2, 40), (29, 44), (56, 40)], BOLD)
            path(s, p, [(6, 32), (52, 32)], BOLD)
        else:
            loop(s, p, [(8, 8), (50, 8), (29, 40)], EDGE)
            path(s, p, [(29, 40), (36, 8)], DETAIL)
            circle(s, p, 46, 44, 5, DETAIL)
