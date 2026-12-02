from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import block, front, map_pin, slab, tube

DESCRIPTION = "A park drinking fountain on its pedestal arcs water into a basin, beside a map pin marking it in bold."


def draw(s):
    slab(s, -24, -20, 0, 66, 56, 3, 2)
    block(s, -12, -10, 3, 26, 22, 44, 3)
    f = front(s, -12, 12, 3)
    f.box(6, 6, 14, 26, 2, DETAIL)
    top = block(s, -24, -18, 47, 50, 40, 8, 8)
    top.box(5, 5, 40, 30, 10, EDGE)
    top.oval(25, 20, 3, 3, DETAIL)
    tube(s, [(-12, 2, 55), (-12, 2, 61), (-8, 2, 63)], 2.2, EDGE)
    s.line([(-8 + 14*t/24, 2, 63 + 14*(t/24)*(1 - t/24) - 8*(t/24)**2) for t in range(25)], DETAIL)
    map_pin(s, 50, 10, 30, 14, 5, BOLD)
