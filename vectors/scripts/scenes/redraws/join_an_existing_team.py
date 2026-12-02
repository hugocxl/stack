from scenes.redraws._s4 import *

DESCRIPTION = "Three team badges hang on the hooks of a pegboard, and a fourth badge is being hung on the open hook."


def draw(s):
    board = F(0, 0, 0)
    slab(s, board, squircle(180, 120, 4), 5)
    for r in range(6):
        for c in range(12):
            circle(s, board, 10 + c*14.5, 12 + r*18, 1.3, GUIDE)
    for i in range(4):
        x = 12 + i*42
        ink = BOLD if i == 3 else EDGE
        s.tube([(x + 18, 0, 104), (x + 18, 9, 104), (x + 18, 9, 108)], 1.4)
        z = 30 if i < 3 else 22
        y = 7 if i < 3 else 14
        s.line([(x + 18, y - 3, 104), (x + 4, y - 3, z + 52), (x + 32, y - 3, z + 52), (x + 18, y - 3, 104)], DETAIL)
        c = F(x, y, z)
        slab(s, c, squircle(36, 52, 4), 1.6, ink)
        rect(s, c, 12, 44, 12, 3, 1.5, DETAIL)
        circle(s, c, 18, 30, 7, DETAIL)
        lines(s, c, 7, 14, [22, 14], 6, EDGE if i == 3 else DETAIL)
