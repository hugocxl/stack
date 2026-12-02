from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, slab

DESCRIPTION = "One building brick lifts off a studded baseplate, drawn in bold above the bare studs of the spot it left."


def studs(s, x, y, z, nx, ny, ink=EDGE):
    for j in range(ny):
        for i in range(nx):
            s.disk(x + 6 + i*12, y + 6 + j*12, z, 3.6, 3.6, 2.4, ink)


def draw(s):
    slab(s, 0, 0, 0, 96, 96, 4, 1)
    studs(s, 0, 0, 4, 8, 8, DETAIL)
    for (x, y) in ((0, 0), (48, 0), (0, 24), (0, 48), (48, 72)):
        block(s, x + .4, y + .4, 4, 47.2, 23.2, 14)
        studs(s, x, y, 18, 4, 2)
    block(s, 48.4, 36.4, 46, 47.2, 23.2, 14, 0, BOLD)
    studs(s, 48, 36, 60, 4, 2, BOLD)
