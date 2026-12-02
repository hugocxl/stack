from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, side

DESCRIPTION = "A server rack cabinet stands with its smoked glass door shut over stacked servers, its handle lock in bold."


def draw(s):
    block(s, 0, 0, 0, 66, 70, 120, 1)
    sd = side(s, 66, 70, 0)
    for j in range(16):
        sd.line([(10, 20 + j*5), (60, 20 + j*5)], DETAIL)
    f = front(s, 0, 70, 0)
    f.box(4, 4, 58, 112, 1, EDGE)
    for j in range(7):
        f.box(8, 10 + j*14, 46, 10, .6, DETAIL)
        f.oval(48, 15 + j*14, 1.2, 1.2, DETAIL)
        for i in range(4):
            f.line([(11 + i*3, 13 + j*14), (11 + i*3, 17 + j*14)], DETAIL)
    h = f.raise_(56, 50, 4, 20, 2, 1, BOLD)
    h.oval(2, 14, 1, 1, BOLD)
