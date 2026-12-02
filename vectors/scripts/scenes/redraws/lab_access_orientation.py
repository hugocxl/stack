from scenes.redraws._s4 import *

DESCRIPTION = "A laboratory door with a round window has a keycard reader beside it, a badge held to the reader."


def draw(s):
    s.box(-8, 0, 0, 96, 12, 150, 1)
    s.box(0, 6, 0, 80, 10, 140, 2)
    d = F(0, 16, 0)
    circle(s, d, 40, 102, 16, EDGE)
    circle(s, d, 40, 102, 12, DETAIL)
    rect(s, d, 10, 10, 60, 60, 2, GUIDE)
    s.box(66, 16, 58, 6, 8, 20, 2)
    loop(s, d, [(24, 40), (56, 40), (40, 66)], DETAIL)
    circle(s, d, 40, 50, 1.2, DETAIL)
    path(s, d, [(40, 54), (40, 60)], DETAIL)
    s.box(100, 4, 60, 28, 8, 40, 4)
    rd = F(100, 12, 60)
    for r in (5, 9, 13):
        path(s, rd, arc(14, 22, r, 50, 130, 10), DETAIL)
    circle(s, rd, 14, 8, 2, BOLD)
    c = F(96, 22, 66)
    slab(s, c, squircle(36, 24, 3), 1.6, BOLD)
    rect(s, c, 4, 6, 10, 12, 1.5, DETAIL)
    lines(s, c, 18, 15, [14, 10], 5)
