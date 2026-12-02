from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk

DESCRIPTION = "A keyboard has its command key and K key pressed together, the shortcut that opens the command palette."


def draw(s):
    blk(s, 0, 0, 0, 136, 52, 6, 4)
    s.line([(4, 4, 6), (132, 4, 6)], DETAIL)
    pressed = {(7, 2)}
    rows = [(13, 0), (13, 3), (12, 5), (11, 7)]
    for j, (n, off) in enumerate(rows):
        for i in range(n):
            x = 4 + off + i*9.4
            ink = BOLD if (i, j + 1) in pressed else EDGE
            h = 1.2 if (i, j + 1) in pressed else 3
            s.box(x, 6 + j*9.2, 6, 8, 8, h, 1.4, ink)
    y = 6 + 4*9.2
    for i, w in enumerate((10, 10, 13)):
        x = 4 + sum((10, 10, 13)[:i]) + i*1.4
        ink = BOLD if i == 1 else EDGE
        s.box(x, y, 6, w, 8, 1.2 if i == 1 else 3, 1.4, ink)
    s.box(40, y, 6, 56, 8, 3, 1.4)
    for i in range(3):
        s.box(98 + i*12, y, 6, 10.6, 8, 3, 1.4)
