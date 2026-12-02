from scenes.redraws._s4 import *

DESCRIPTION = "A batch certificate with a ribbon seal and a lot barcode stands in a holder before a stack of identical product cartons."


def draw(s):
    for i in range(2):
        for j in range(2):
            s.box(10 + j*52, -60, i*36, 48, 40, 34, 1.5)
    s.box(10, -60, 72, 48, 40, 34, 1.5)
    s.box(0, 0, 0, 120, 26, 8, 3)
    c = lean(8, 14, 8, 10)
    slab(s, c, squircle(104, 76, 2), 1.2)
    rect(s, c, 5, 5, 94, 66, 1.5, DETAIL)
    lines(s, c, 12, 58, [50, 36], 7, EDGE)
    barcode(s, c, 12, 14, 46, 14, DETAIL)
    slab(s, sub(c, 82, 24), [(-5, 0), (-2, -16), (0, -12), (2, -16), (5, 0)], .6, BOLD)
    slab(s, lift(c, 1), oval(82, 26, 12, 12, count=48)[:-1], 2, BOLD)
    star(s, lift(c, 1), 82, 26, 6, EDGE)
