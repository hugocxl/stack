from scenes.redraws._s4 import *

DESCRIPTION = "A new print slides down into a standing picture frame while the old print lies flat beside it."


def draw(s):
    s.box(-6, -14, 0, 112, 20, 4, 2)
    back = F(0, -3, 4)
    slab(s, back, squircle(100, 74, 2), 3)
    p = F(10, -2.2, 34)
    slab(s, p, squircle(80, 58, 1), .6, BOLD)
    photo(s, p, 4, 4, 72, 50, EDGE)
    f = F(0, 2, 4)
    out = squircle(100, 74, 3)
    hole = [(10, 10), (90, 10), (90, 64), (10, 64)]
    slab(s, f, [(0, 0), (100, 0), (100, 74), (90, 74), (90, 10), (10, 10), (10, 74), (0, 74)], 3)
    path(s, f, [(10, 74), (10, 10), (90, 10), (90, 74)], DETAIL)
    s.line([(0, 2, 78), (100, 2, 78)], EDGE)
    arrow2d(s, F(0, 2.5, 0), [(50, 118), (50, 98)], BOLD, 6)
    q = sheet(s, 112, 20, 0, 60, 46, fold=0, depth=1)
    photo(s, q, 4, 4, 52, 38, DETAIL)
