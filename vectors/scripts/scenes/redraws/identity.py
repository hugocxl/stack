from scenes.redraws._s4 import *

DESCRIPTION = "An ID card with a portrait and a chip floats just above the contactless pad of its matching reader."


def draw(s):
    s.box(0, 0, 0, 84, 62, 20, 6)
    top = G(0, 62, 20)
    rect(s, top, 8, 8, 68, 46, 4, DETAIL)
    for r in (8, 14, 20):
        path(s, top, arc(42, 18, r, 50, 130, 12), DETAIL)
    circle(s, top, 42, 18, 2, EDGE)
    circle(s, F(0, 62, 0), 74, 10, 2, BOLD)
    for cx, cy in ((10, 8), (74, 8), (74, 54)):
        s.line([(cx, 62 - cy, 22), (cx, 62 - cy, 44)], GUIDE, dashed=True)
    c = G(4, 58, 46)
    slab(s, c, squircle(76, 50, 5), 3, BOLD)
    person_mark(s, c, 18, 26, 18, EDGE)
    rect(s, c, 6, 6, 26, 36, 2, DETAIL)
    lines(s, c, 38, 38, [28, 22, 30], 6)
    rect(s, c, 56, 6, 13, 10, 2, EDGE)
