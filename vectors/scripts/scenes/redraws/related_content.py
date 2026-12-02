from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s2 import front, line, plate, rows, rrect
from scenes.redraws._s7 import chain_pair

DESCRIPTION = "Two staggered article booklets stand in a desk file, joined at their right edges by a pair of interlocked chain links."


def booklet(s, x, y, z, ink=EDGE):
    p = front(x, y, z)
    plate(s, p, 0, 0, 60, 80, 4, 2, ink)
    rrect(s, p, 6, 46, 48, 26, 1.5, DETAIL)
    line(s, p, [(10, 52), (22, 64), (30, 56), (38, 66), (50, 52)], DETAIL)
    rows(s, p, 6, 36, (40, 48, 44, 30), 6)


def draw(s):
    s.box(-6, -6, 0, 96, 44, 3, 2, DETAIL)
    s.box(-6, -6, 3, 4, 44, 24, 1)
    booklet(s, 0, 8, 3)
    booklet(s, 20, 26, 10, BOLD)
    s.box(-6, 34, 3, 96, 4, 24, 1)
    chain_pair(s, 72, 18, 78, 16)
