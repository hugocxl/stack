from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, magnifier, tube

DESCRIPTION = "A network switch with a row of ports and status lights forwards one cable in bold, a magnifier lying in front of it."


def draw(s):
    block(s, 0, 0, 0, 140, 50, 20, 2)
    f = front(s, 0, 50, 0)
    for i in range(8):
        f.box(8 + i*12, 4, 9, 8, .6, DETAIL)
        f.oval(12.5 + i*12, 15, 1, 1, BOLD if i in (2, 5) else DETAIL)
    f.box(110, 4, 22, 10, 1, DETAIL)
    for i, ink in ((2, BOLD), (5, EDGE)):
        x = 12.5 + i*12
        tube(s, [(x, 52, 8), (x, 62, 8), (x + 10, 80, 1.5), (x + 30, 96, 1.5)], 1.6, ink)
    magnifier(s, 116, 90, 0, 14, 22, (1, .3))
