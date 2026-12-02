from scenes.redraws._s4 import *

DESCRIPTION = "A whiteboard on its stand lists three action items, the first two ticked, a marker resting on the tray."


def draw(s):
    for x in (10, 130):
        s.box(x - 14, -18, 0, 28, 36, 4, 2)
        s.tube([(x, 0, 4), (x, 0, 34)], 2.2)
    b = F(0, 3, 30)
    slab(s, b, squircle(140, 90, 3), 4)
    rect(s, b, 5, 5, 130, 80, 2, DETAIL)
    for k in range(3):
        v = 64 - k*22
        rect(s, b, 16, v - 6, 12, 12, 2, EDGE)
        if k < 2:
            mark(s, b, "check", 22, v, 5, BOLD)
        lines(s, b, 36, v, [70 - k*12], 0, EDGE if k == 2 else DETAIL)
    s.box(0, 3, 26, 140, 10, 4, 1)
    s.tube([(80, 8, 32), (110, 8, 32)], 2.4, BOLD)
