from scenes.redraws._s1 import BOLD, DETAIL, EDGE, arrow, blk, tray

DESCRIPTION = "A messy stack of uneven code blocks on the left is rebuilt as neatly aligned rows in a tray on the right."


def aligned(s, floor, w, d, h):
    x, y, z = floor(0, 0)
    for k, length in enumerate((40, 28, 34, 22, 40)):
        blk(s, x + 3, y + 3 + k*10, z, length, 8, 6, 1, BOLD if k == 2 else EDGE)


def draw(s):
    for k, (dx, length) in enumerate(((0, 30), (8, 18), (-4, 34), (6, 24), (2, 14))):
        blk(s, dx + 6, 14, k*7, length, 10, 7, 1)
    arrow(s, [(40, 30, 0), (56, 30, 0)], EDGE, 5)
    tray(s, 60, 0, 0, 50, 58, 7, 2, aligned)
