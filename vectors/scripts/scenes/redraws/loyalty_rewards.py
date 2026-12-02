from scenes.redraws._s4 import *

DESCRIPTION = "A loyalty punch card lies with all but its last slot stamped, and a rubber stamp hovers over that final slot."


def draw(s):
    c = G(0, 80, 0)
    s.box(0, 0, 0, 170, 80, 2, 6)
    c = G(0, 80, 2)
    lines(s, c, 12, 66, [60, 40], 7, EDGE)
    for k in range(6):
        u = 22 + k*25
        circle(s, c, u, 28, 10, DETAIL)
        if k < 5:
            star(s, c, u, 28, 6, EDGE)
    x, y = 22 + 5*25, 80 - 28
    rect(s, c, x - 12, 16, 24, 24, 3, BOLD) if False else None
    s.disk(x, y, 26, 12, 12, 7, BOLD)
    s.disk(x, y, 33, 9, 9, 4)
    turned(s, [(4, 0), (3.5, 12), (8, 20), (7, 26), (.1, 28)], x, y, 37, steps=4)
    s.line([(x, y + 12, 3), (x, y + 12, 24)], GUIDE, dashed=True)
