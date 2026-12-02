from scenes.redraws._s4 import *

DESCRIPTION = "A label strip slid into a drawer's label holder runs past the holder's right edge, too long for its slot."


def draw(s):
    s.box(0, 0, 0, 140, 90, 60, 3)
    f = F(0, 90, 0)
    rect(s, f, 50, 34, 40, 6, 3, EDGE)
    s.box(30, 90, 14, 60, 3, 3, .5)
    s.box(30, 90, 14, 3, 3, 22, .5)
    s.box(87, 90, 14, 3, 3, 22, .5)
    lab = F(33, 92, 17)
    slab(s, lab, [(0, 0), (86, 0), (86, 16), (0, 16)], .5, BOLD)
    lines(s, lab, 4, 8, [74], 0, EDGE)
    path(s, F(33, 93, 17), [(57, -4), (57, 20)], GUIDE)
    s.box(0, 0, 60, 140, 90, 3, 2)
