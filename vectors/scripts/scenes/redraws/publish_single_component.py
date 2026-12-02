from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._s6 import block, slab

DESCRIPTION = "One bold building brick lifts high off a studded baseplate, guide lines dropping to the bare studs of the spot it left."


def studs(s, x, y, z, nx, ny, ink=EDGE):
    for j in range(ny):
        for i in range(nx):
            s.disk(x + 6 + i*12, y + 6 + j*12, z, 3.6, 3.6, 2.4, ink)


def draw(s):
    slab(s, 0, 0, 0, 96, 72, 4, 1)
    studs(s, 0, 0, 4, 8, 6, DETAIL)
    for (x, y) in ((0, 0), (48, 0), (0, 24), (0, 48), (48, 48)):
        block(s, x + .4, y + .4, 4, 47.2, 23.2, 14)
        studs(s, x, y, 18, 4, 2, DETAIL)
    for (a, b) in ((48.4, 47.6), (95.6, 47.6), (95.6, 24.4)):
        s.line([(a, b, 6.4), (a, b, 70)], GUIDE, dashed=True)
    block(s, 48.4, 24.4, 72, 47.2, 23.2, 14, 0, BOLD)
    studs(s, 48, 24, 86, 4, 2, BOLD)
