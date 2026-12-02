from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, panel

DESCRIPTION = "A charging rack holds a row of handheld audio guides, one rental lifted out in bold above its empty slot."


def handset(s, x, y, z, ink=EDGE):
    f = panel(s, x, y, z, 18, 54, 6, 4, ink)
    f.box(3, 36, 12, 12, 2, DETAIL)
    for j in range(3):
        for i in range(3):
            f.oval(4.5 + i*4.5, 10 + j*7, 1.4, 1.4, DETAIL)
    f.oval(9, 30, 2.4, 2.4, ink)


def draw(s):
    block(s, 0, 0, 0, 132, 30, 10, 2)
    for i in range(5):
        if i == 2:
            continue
        handset(s, 6 + i*25, 20, 8)
    block(s, 0, 0, 10, 132, 30, 14, 2)
    f = front(s, 0, 30, 10)
    for i in range(5):
        f.oval(15 + i*25, 7, 1.6, 1.6, BOLD if i == 2 else DETAIL)
    handset(s, 56, 22, 50, BOLD)
