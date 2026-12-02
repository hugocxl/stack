from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import ground, line

DESCRIPTION = "Raised time blocks of different lengths sit in separate day rows on a thick calendar board with an hour grid."


def draw(s):
    W, D = 140, 92
    s.box(0, 0, 0, W, D, 6, 5)
    top = ground(0, D, 6)
    line(s, top, [(22, 4), (22, D - 4)], EDGE)
    for c in range(1, 8):
        u = 22 + c*16
        line(s, top, [(u, 4), (u, D - 4)], DETAIL)
    for r in range(1, 5):
        v = 4 + r*17
        line(s, top, [(4, v), (W - 4, v)], DETAIL)
    for r in range(5):
        line(s, top, [(6, 10 + r*17), (16, 10 + r*17)], DETAIL)
    blocks = ((0, 24, 46, EDGE), (1, 56, 30, EDGE), (2, 40, 60, BOLD), (3, 88, 44, EDGE), (4, 24, 28, EDGE))
    for r, u, length, ink in blocks:
        y = D - (4 + r*17) - 14
        s.box(u + 1, y, 6, length, 11, 5 if ink != BOLD else 9, 2.5, ink)
