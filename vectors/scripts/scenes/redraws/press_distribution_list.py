from geometry import BOLD, DETAIL
from scenes.redraws._s6 import panel, slab, spanel

DESCRIPTION = "A newsroom mail-sorting rack of pigeonholes holds press releases, one envelope pulled forward in bold."


def draw(s):
    W, D, H, cols, rows = 30, 34, 26, 4, 3
    panel(s, 0, 2, 0, cols*W + 2, rows*H + 2, 2)
    for j in range(rows):
        slab(s, 0, 2, j*H, cols*W + 2, D, 2)
        for i in range(cols):
            x, zz = i*W + 2, j*H + 2
            if (i, j) != (2, 1):
                for k in range(2 if (i + j) % 2 else 1):
                    e = panel(s, x + 3 + k*2, 24 + k*6, zz, W - 8, 20 - k*3, .8)
                    e.line([(0, 20 - k*3), ((W - 8)/2, 13 - k*3), (W - 8, 20 - k*3)], DETAIL)
            spanel(s, x + W, D + 2, zz, D, H - 2, 2)
        spanel(s, 2, D + 2, j*H + 2, D, H - 2, 2)
    slab(s, 0, 2, rows*H, cols*W + 2, D, 2)
    e = slab(s, 2*W + 4, 22, H + 2, W - 6, 40, 1.6, 1, BOLD)
    e.line([(0, 40), ((W - 6)/2, 30), (W - 6, 40)], BOLD)
    e.rows(4, 12, (12,), 5)
