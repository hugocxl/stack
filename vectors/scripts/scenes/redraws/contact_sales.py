from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, lines, slab, squircle, tilt, top
from scenes.redraws._sf import handset

DESCRIPTION = "A desk card holder props up a stack of sales business cards, the front card printed with a phone handset."


def draw(s):
    blk(s, 0, 0, 0, 70, 30, 6, 2)
    for k in range(5):
        at = tilt(5, 20 - k*2.2, 6, 70)
        slab(s, at, squircle(60, 36, 1.5), .6, BOLD if k == 0 else EDGE)
    at = tilt(5, 20, 6, 70)
    handset(s, lambda u, v: at(14 + u, 20 + v), .3)
    lines(s, at, 28, 26, (24, 18), 5, EDGE)
    lines(s, at, 28, 14, (20, 26), 4, DETAIL)
    blk(s, 0, 24, 6, 70, 6, 8, 1.5)
