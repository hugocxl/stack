from scenes.redraws._s4 import *

DESCRIPTION = "A shipping label sits squarely inside four printed corner guides on the side of a taped carton, a dispenser roll beside it."


def draw(s):
    s.box(0, 0, 0, 130, 90, 70, 1.5)
    for k in (-4, 4):
        s.line([(65 + k, 0, 70), (65 + k, 90, 70), (65 + k, 90, 58)], DETAIL)
    f = F(0, 90, 0)
    for (u, v, du, dv) in ((24, 12, 1, 1), (106, 12, -1, 1), (106, 58, -1, -1), (24, 58, 1, -1)):
        path(s, f, [(u, v + dv*8), (u, v), (u + du*8, v)], EDGE)
    lab = F(28, 90.4, 16)
    slab(s, lab, squircle(74, 38, 1.5), .5, BOLD)
    lines(s, lab, 6, 30, [30, 22], 6, EDGE)
    barcode(s, lab, 6, 5, 34, 10, DETAIL)
    rect(s, lab, 48, 5, 20, 20, 1, DETAIL)
    side = R(130, 90, 0)
    rect(s, side, 14, 30, 30, 20, 2, GUIDE)
    s.box(150, 30, 0, 50, 26, 6, 2)
    paper_roll(s, 158, 36, 6, 12, 34)
