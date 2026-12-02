from math import cos, radians, sin
from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, tilted, turned

DESCRIPTION = "A cookbook stands open on a kitchen stand beside a large mixing bowl with a whisk resting in the batter, the current step in bold."


def draw(s):
    block(s, -4, 4, 0, 104, 30, 4, 2)
    b = tilted(s, 0, 16, 4, 96, 70, 22, 3, 2)
    b.raise_(-2, 0, 100, 4, 6)
    for k in (0, 1):
        pg = b.at(4 + k*46, 6, 3.2)
        pg.box(0, 0, 42, 58, 1, EDGE)
        for j in range(6):
            pg.oval(5, 50 - j*8, 1.6, 1.6, DETAIL)
            pg.line([(10, 50 - j*8), (36 - (j % 2)*8, 50 - j*8)], BOLD if (k, j) == (1, 2) else DETAIL)
    x, y = 150, 70
    turned(s, [(.1, 0), (16, 0), (18, 2), (34, 10), (44, 24), (46, 34), (47, 36)], x, y, 0)
    s.line([(x + 44*cos(radians(a)), y + 44*sin(radians(a)), 36) for a in range(0, 361, 6)], EDGE)
    s.line([(x + 39*cos(radians(a)), y + 39*sin(radians(a)), 28) for a in range(-200, 21, 6)], DETAIL)
    s.tube([(x - 8, y, 30), (x - 50, y, 70)], 1.8, EDGE)
    for d in (-6, -2, 2, 6):
        s.line([(x - 22, y, 46), (x - 14 + d*.5, y, 38), (x - 6 + d, y, 30), (x + 2, y, 26), (x - 6 - d*.2, y, 24)], DETAIL)
