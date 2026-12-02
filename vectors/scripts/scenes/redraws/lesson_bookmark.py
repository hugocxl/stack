from scenes.redraws._s4 import *

DESCRIPTION = "A closed lesson book lies flat with a notched ribbon bookmark hanging out over its front edge."


def draw(s):
    cover = book_closed(s, 0, 0, 0, 120, 150, 16)
    rect(s, cover, 20, 90, 84, 40, 3, DETAIL)
    loop(s, cover, [(42, 116), (62, 124), (82, 116), (62, 108)], EDGE)
    path(s, cover, [(50, 112), (50, 104), (74, 104), (74, 112)], DETAIL)
    lines(s, cover, 30, 70, [64, 50], 8)
    x = 86
    s.face([(x, 150, 14.2), (x + 10, 150, 14.2), (x + 10, 151, 13), (x, 151, 13)], BOLD)
    ribbon = F(x, 151.2, 0)
    slab(s, ribbon, [(0, -24), (5, -18), (10, -24), (10, 13), (0, 13)], .6, BOLD)
