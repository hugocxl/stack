from scenes.redraws._s4 import *

DESCRIPTION = "An open lab notebook pairs ruled observations with a sketch of cells in a dish, a pencil lying across it."


def draw(s):
    left, right = book_open(s, 0, 0, 0, 180, 120, 6)
    for k in range(11):
        path(s, left, [(8, 110 - k*9), (82, 110 - k*9)], GUIDE)
    lines(s, left, 10, 104, [50, 60, 44, 0, 58, 50, 62, 0, 40], 9)
    circle(s, right, 44, 64, 30, EDGE)
    circle(s, right, 44, 64, 26, DETAIL)
    for u, v, r in ((34, 72, 6), (52, 74, 5), (44, 58, 7), (60, 58, 4), (30, 54, 4)):
        circle(s, right, u, v, r, BOLD if (u, v) == (44, 58) else DETAIL)
        circle(s, right, u + r*.2, v, r*.3, DETAIL)
    lines(s, right, 10, 22, [60, 44], 8)
    pencil(s, 110, 104, 8.2, 64, 2.8)
