from scenes.redraws._s4 import *

DESCRIPTION = "A rotary date stamp with its band wheels set stands over an invoice, one wheel turned to the new due date."


def draw(s):
    sh = sheet(s, 0, 0, 0, 110, 130, fold=14)
    lines(s, sh, 10, 110, [40, 30], 7, EDGE)
    for k in range(4):
        path(s, sh, [(10, 84 - k*9), (60, 84 - k*9)], DETAIL)
        path(s, sh, [(78, 84 - k*9), (96, 84 - k*9)], DETAIL)
    rect(s, sh, 10, 14, 50, 16, 2, BOLD)
    for k in range(4):
        path(s, sh, [(14 + k*11, 19), (20 + k*11, 25)], BOLD)
    x0, y0 = 30, 18
    s.box(x0, y0, 30, 60, 30, 6, 2)
    for x in (x0, x0 + 56):
        s.box(x, y0 + 4, 36, 4, 22, 34, 2)
    for i in range(4):
        x = x0 + 9 + i*11
        ink = BOLD if i == 2 else EDGE
        side = R(x + 8, y0 + 26, 46)
        s.box(x, y0 + 4, 40, 9, 22, 20, 4, ink)
        for k in range(1, 4):
            s.line([(x, y0 + 4 + 5.5*k, 60.2), (x + 9, y0 + 4 + 5.5*k, 60.2)], DETAIL)
    s.box(x0, y0 + 4, 70, 60, 22, 4, 2)
    turned(s, [(7, 0), (6, 10), (6.5, 20), (11, 28), (10, 34), (.1, 36)], x0 + 30, y0 + 15, 74, steps=4)
