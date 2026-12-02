from math import cos, radians, sin

from scenes.redraws._s1 import BOLD, DETAIL, EDGE, blk, front, leg, prism, seg, slab, top

DESCRIPTION = "A path runs past three carved milestone stones, the last one planted with a flag."


def stone(s, x, y, ink=EDGE):
    blk(s, x, y, 0, 16, 10, 20, .8, ink)
    ring = [(x + 8 + 8*cos(radians(a)), y + 10, 20 + 8*sin(radians(a))) for a in range(0, 181, 10)]
    prism(s, ring, (0, -10, 0), ink)
    fr = front(x, y + 10, 0)
    seg(s, fr, [(4, 18), (12, 18)], DETAIL)
    seg(s, fr, [(4, 13), (12, 13)], DETAIL)


def draw(s):
    path = slab(s, top(-10, 26, .8), [(0, 0), (150, 0), (150, 22), (0, 22)], .8)
    for u in range(4, 146, 12):
        seg(s, path, [(u, 11), (u + 5, 11)], DETAIL)
    for k, x in enumerate((0, 50, 100)):
        stone(s, x, 10, BOLD if k == 2 else EDGE)
    leg(s, 120, 12, 0, 62, 1.2)
    slab(s, front(121, 12, 46), [(0, 0), (22, 0), (16, 8), (22, 16), (0, 16)], .8, BOLD)
