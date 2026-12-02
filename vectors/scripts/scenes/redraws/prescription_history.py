from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, slab, tilted

DESCRIPTION = "A weekly pill organizer has seven lidded compartments, the taken days flipped open and today's lid in bold."


def draw(s):
    block(s, 0, 0, 0, 154, 34, 14, 3)
    for i in range(7):
        x = 3 + i*21.5
        if i < 3:
            tilted(s, x, 2, 14, 19, 26, -70, 1.4, 2)
            for k in range(2):
                s.disk(x + 6 + k*7, 16 + k*4, 10.5, 3, 3, 2)
        else:
            lid = slab(s, x, 2, 14, 19, 30, 2, 2, BOLD if i == 3 else EDGE)
            lid.raise_(6, 24, 7, 4, 1, 1)
            if i == 3:
                lid.oval(9.5, 12, 4, 4, BOLD)
    s.line([(0, 34, 7), (154, 34, 7)], DETAIL)
