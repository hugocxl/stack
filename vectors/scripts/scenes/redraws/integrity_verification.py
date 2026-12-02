from scenes.redraws._s4 import *

DESCRIPTION = "An archive carton is closed with an unbroken numbered wire seal through its lid hasp and a barcoded custody label."


def draw(s):
    s.box(0, 0, 0, 130, 90, 60, 2)
    s.box(-2, -2, 60, 134, 94, 10, 2)
    top = G(-2, 92, 70)
    rect(s, top, 40, 30, 54, 34, 2, DETAIL)
    f = F(0, 90, 0)
    for u in (12, 118):
        rect(s, f, u - 6, 30, 12, 8, 4, DETAIL)
    lab = F(30, 90.4, 10)
    slab(s, lab, squircle(70, 26, 2), .5)
    barcode(s, lab, 6, 6, 40, 14, DETAIL)
    lines(s, lab, 52, 18, [12, 8], 5)
    s.box(58, 92, 50, 14, 3, 18, 1.5)
    s.tube([(65, 95, 56), (65, 101, 56), (65, 101, 40), (65, 96, 36)], 1, BOLD)
    s.box(60, 96, 26, 10, 6, 12, 2, BOLD)
    path(s, F(60, 102, 26), [(3, 6), (7, 6)], EDGE)
