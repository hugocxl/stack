from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, tilted, turned

DESCRIPTION = "A desk book stand props an open book upright under a clip-on reading lamp, the lamp's beam edge in bold."


def draw(s):
    block(s, -6, 10, 0, 136, 40, 4, 2)
    b = tilted(s, -4, 22, 4, 128, 84, 20, 4, 2)
    b.raise_(-2, 0, 132, 4, 6)
    p = b.at(4, 6, 6)
    for k in (0, 1):
        pg = p.at(k*60, 0)
        pg.box(0, 0, 58, 72, 1, EDGE)
        for j in range(9):
            pg.line([(6, 62 - j*6), (50 - (j % 3)*6, 62 - j*6)], DETAIL)
    s.tube([(118, 10, 88), (122, 10, 112), (100, 10, 124)], 1.4, EDGE)
    turned(s, [(2, 0), (5, -3), (11, -12), (12, -14)], 96, 10, 126)
    s.line([(84, 10, 112), (60, 10, 60)], BOLD, dashed=True)
