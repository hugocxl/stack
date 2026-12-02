from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, panel, tube

DESCRIPTION = "A wooden abacus balances two ledgers in its rows of beads, one matched bead slid across in bold."


def draw(s):
    W, H = 140, 90
    block(s, -6, 0, 0, 12, 24, 6, 1)
    block(s, W - 6, 0, 0, 12, 24, 6, 1)
    panel(s, -4, 14, 6, 8, H, 8)
    for j in range(6):
        zz = 18 + j*12
        tube(s, [(4, 10, zz), (W - 4, 10, zz)], .6, EDGE)
        n = (4, 6, 3, 5, 2, 4)[j]
        for k in range(n):
            ink = BOLD if (j, k) == (2, 2) else EDGE
            xx = 10 + k*9 if not (j, k) == (2, 2) else W - 20
            block(s, xx - 4, 6, zz - 4.5, 8, 8, 9, 4, ink)
        for k in range(8 - n):
            block(s, W - 14 - k*9 - 12, 6, zz - 4.5, 8, 8, 9, 4)
    panel(s, W - 4, 14, 6, 8, H, 8)
    panel(s, -4, 14, 6 + H, W + 8, 8, 8)
    panel(s, -4, 14, 6, W + 8, 6, 8)
    panel(s, 66, 14, 6, 4, H, 8)
