from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, side

DESCRIPTION = "A tower backup power unit with vents and outlets on its face shows a bold battery gauge carrying the load."


def draw(s):
    block(s, 0, 0, 0, 44, 90, 100, 3)
    f = front(s, 0, 90, 0)
    f.box(6, 64, 32, 26, 2, EDGE)
    f.box(10, 70, 20, 12, 1, BOLD)
    for k in range(4):
        f.box(11.5 + k*4.6, 72, 3.2, 8, 0, BOLD if k < 3 else DETAIL)
    f.box(30, 74, 4, 4, .6, BOLD)
    for k in range(2):
        f.box(10, 12 + k*22, 24, 16, 3, EDGE)
        f.line([(18, 18 + k*22), (18, 22 + k*22)], DETAIL)
        f.line([(26, 18 + k*22), (26, 22 + k*22)], DETAIL)
    f.oval(22, 57, 3, 3, EDGE)
    sd = side(s, 44, 90, 0)
    for j in range(12):
        sd.line([(14, 14 + j*6), (76, 14 + j*6)], DETAIL)
    block(s, 6, 6, 100, 32, 10, 3, 1)
