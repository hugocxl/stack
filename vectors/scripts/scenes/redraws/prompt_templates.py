from geometry import BOLD, DETAIL
from scenes.redraws._s6 import slab

DESCRIPTION = "A drafting stencil plate lies flat with cut-out template shapes and ruler ticks, one cut-out traced in bold."


def draw(s):
    slab(s, 6, -8, 0, 140, 70, .6)
    p = slab(s, 0, 0, .6, 140, 70, 2.2, 6)
    for i in range(20):
        p.line([(6 + i*6.4, 64), (6 + i*6.4, 60 if i % 5 else 56)], DETAIL)
    p.box(10, 12, 30, 20, 3, DETAIL)
    p.box(10, 36, 30, 14, 7, DETAIL)
    p.oval(62, 30, 12, 12, DETAIL)
    p.box(86, 10, 44, 10, 2, BOLD)
    p.box(86, 26, 44, 10, 2, DETAIL)
    p.box(86, 42, 20, 10, 2, DETAIL)
    p.box(110, 42, 20, 10, 5, DETAIL)
