from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, tilted, turned

DESCRIPTION = "A cookbook stands open on a kitchen book stand beside a mixing bowl with a whisk, the current step in bold."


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
    turned(s, [(.1, 0), (12, 0), (24, 8), (30, 20), (31, 22)], 140, 40, 0)
    s.line([(140 + 26*__import__("math").cos(a/57.3), 40 + 26*__import__("math").sin(a/57.3), 22) for a in range(0, 361, 10)], EDGE)
    s.tube([(134, 36, 14), (120, 24, 50)], 1.4, EDGE)
    for d in (-3, 0, 3):
        s.line([(134 + d, 36, 14), (130 + d*2, 33, 22), (134, 36, 30)], DETAIL)
