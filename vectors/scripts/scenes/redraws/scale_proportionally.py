from geometry import BOLD, DETAIL, EDGE, GUIDE
from scenes.redraws._kit import arrow
from scenes.redraws._s2 import ground, line, rrect

DESCRIPTION = "A framed picture tile with corner handles lies inside a larger dashed outline of the same proportions, a diagonal arrow pulling its far corner out."


def handle(s, x, y, z, ink=EDGE):
    s.box(x - 3, y - 3, z, 6, 6, 3, 1, ink)


def draw(s):
    W, D = 120, 90
    s.line([(0, 0, 0), (W, 0, 0), (W, D, 0), (0, D, 0), (0, 0, 0)], GUIDE, True)
    w, d = 72, 54
    s.box(0, D - d, 0, w, d, 5, 2)
    top = ground(0, D, 5)
    rrect(s, top, 5, 5, w - 10, d - 10, 1.5, DETAIL)
    line(s, top, [(10, 12), (26, 28), (36, 20), (52, 36), (62, 26)], EDGE)
    for (x, y) in ((0, D - d), (w, D - d), (0, D), (w, D)):
        handle(s, x, y, 5, BOLD if (x, y) == (w, D - d) else EDGE)
    for (x, y) in ((W, 0), (0, 0), (W, D)):
        handle(s, x, y, 0, DETAIL)
    arrow(s, [(w + 6, D - d - 4.5, 2), (W - 6, 6, 1)], BOLD, head=8)
