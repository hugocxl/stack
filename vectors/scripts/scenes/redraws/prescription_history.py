from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, slab, tilted

DESCRIPTION = "A weekly pill organizer has seven compartments, the taken days' lids standing open over empty wells and today's lid in bold."


def draw(s):
    W = 22
    for i in range(3):
        tilted(s, 3 + i*W, 3, 14, W - 3, 28, 12, 1.4, 2)
    body = block(s, 0, 0, 0, 7*W + 3, 34, 14, 3)
    for i in range(7):
        x = 3 + i*W
        if i < 3:
            body.box(x, 4, W - 3, 26, 3, EDGE)
            body.box(x + 2, 6, W - 7, 22, 2, DETAIL)
        else:
            lid = slab(s, x, 3, 14, W - 3, 28, 2, 3, BOLD if i == 3 else EDGE)
            lid.raise_((W - 3)/2 - 4, 22, 8, 3, 1, 1.2)
            if i == 3:
                lid.oval((W - 3)/2, 12, 4, 4, BOLD)
    f = front(s, 0, 34, 0)
    for i in range(7):
        f.oval(3 + i*W + (W - 3)/2, 7, 1.4, 1.4, DETAIL)
