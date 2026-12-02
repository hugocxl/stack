from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fy, panel, rrect, seg
from scenes.redraws._sf import left_face

DESCRIPTION = "A reception key rack with two rows of pigeonholes holds keys in most slots, one slot's key lifted forward."


def draw(s):
    W, H, D = 130, 70, 20
    s.box(0, 0, 0, W, D, H, 2)
    f = fy(0, D, 0)
    for j in range(2):
        for i in range(5):
            u, v = 5 + i*24.5, 6 + j*32
            rrect(s, f, u, v, 22, 28, 1.2, DETAIL)
            if (i, j) in ((1, 1), (3, 0)):
                continue
            x, z = u + 11, v + 22
            s.box(x - 1, D, z, 2, 4, 2, .4)
            ink = BOLD if (i, j) == (2, 1) else EDGE
            y = D + (10 if ink == BOLD else 3)
            key = left_face(x - 5, y, z - 20)
            panel(s, key, 10, 16, 2, 4, ink)
            circle(s, key, 5, 12, 2, DETAIL)
            s.line([(x, y - 1, z - 4), (x, D + 3, z + 1)], DETAIL)
    s.box(-2, -2, H, W + 4, D + 4, 4, 1.5)
