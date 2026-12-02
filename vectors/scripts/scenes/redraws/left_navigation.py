from scenes.redraws._s4 import *

DESCRIPTION = "An open ring binder shows a column of tabbed dividers down its left edge, one tab pulled out to open its section."


def draw(s):
    left, right = book_open(s, 0, 0, 0, 180, 120, 4)
    for k in range(4):
        s.tube([(88, 18 + k*28, 7), (88, 18 + k*28 + 1, 14), (93, 18 + k*28 + 1, 14), (93, 18 + k*28, 7)], 1.4)
    for k in range(5):
        v = 100 - k*22
        ink = BOLD if k == 1 else EDGE
        g = G(-12 if k == 1 else -6, 120 - v + 18, 6.4)
        slab(s, g, squircle(14, 16, 2), .8, ink)
        path(s, left, [(4, v), (60, v)], GUIDE)
    lines(s, left, 10, 96, [60, 0, 54, 0, 40, 0, 58, 0, 46], 9)
    rect(s, right, 10, 70, 70, 38, 2, DETAIL)
    photo(s, right, 12, 72, 66, 34, GUIDE, frame=False)
    lines(s, right, 10, 58, [70, 60, 72, 50, 66], 9)
