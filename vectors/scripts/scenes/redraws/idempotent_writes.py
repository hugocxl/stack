from scenes.redraws._s4 import *

DESCRIPTION = "A rubber stamp hovers exactly over the single square imprint it has already made on a sheet."


def draw(s):
    sh = sheet(s, 0, 0, 0, 120, 86, fold=12)
    lines(s, sh, 10, 76, [44, 32], 6)
    lines(s, sh, 10, 18, [62, 50, 30], 6)
    rect(s, sh, 58, 28, 36, 36, 3, BOLD)
    sparkle(s, sh, 76, 46, 0.1, GUIDE)
    mark(s, sh, "check", 76, 46, 10, BOLD)
    x0, y0 = 58, 86 - 64
    for cx, cy in ((x0 + 36, y0), (x0 + 36, y0 + 36), (x0, y0 + 36)):
        s.line([(cx, cy, 2), (cx, cy, 50)], GUIDE, dashed=True)
    s.box(x0, y0, 52, 36, 36, 5, 3)
    s.box(x0 + 3, y0 + 3, 57, 30, 30, 9, 3)
    turned(s, [(5, 0), (4, 10), (4.5, 20), (9, 27), (8, 33), (.1, 35)], x0 + 18, y0 + 18, 66, steps=4)
