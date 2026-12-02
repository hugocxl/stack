from scenes.redraws._s4 import *

DESCRIPTION = "A rain cloud hangs over one outlined block of a relief map, dropping a band of rain while the neighbouring blocks stay clear."


def draw(s):
    hs = [[10, 16, 8, 12], [14, 22, 18, 8], [6, 12, 20, 14], [8, 6, 10, 18]]
    for r in range(4):
        for c in range(4):
            ink = BOLD if (c, r) == (1, 1) else EDGE
            s.box(c*30, r*30, 0, 30, 30, hs[r][c], 1, ink)
    for c in range(3):
        for k in range(3):
            x, y = 36 + c*9, 36 + k*9
            s.line([(x, y, hs[1][1] + 4), (x, y, hs[1][1] + 50)], DETAIL, dashed=True)
    cloud(s, 45, 45, 80, 1.0)
