from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, book, slab

DESCRIPTION = "A closed quarterly ledger with a ribbon lies beside a desk calculator, its equals key in bold."


def draw(s):
    c = book(s, 0, 0, 0, 62, 86, 12)
    c.box(14, 14, 34, 16, 1.5, DETAIL)
    c.line([(0, 70), (62, 70)], DETAIL)
    slab(s, 30, 85, 0, 4, 18, .4, 0, BOLD)
    calc = block(s, 76, 10, 0, 50, 72, 8, 4)
    calc.box(6, 6, 38, 14, 2, EDGE)
    calc.rows(14, 13, (22,), 5)
    for j in range(4):
        for i in range(4):
            bold = (i, j) == (3, 3)
            calc.raise_(6 + i*10, 26 + j*10, 8, 7, 1.8 if not bold else 1.8, 1.4, BOLD if bold else EDGE)
