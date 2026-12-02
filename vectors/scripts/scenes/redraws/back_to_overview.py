from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, leaning, loop, rounded, slab, xy

DESCRIPTION = "A tablet on a folding stand shows an overview list of three rows with thumbnails, a bold back arrow in its top bar."


def draw(s):
    s.box(10, -34, 0, 90, 44, 4, 4)
    slab(s, leaning(20, -30, 4, -1.4), rounded(0, 0, 70, 30, 3), 3)
    tab = slab(s, leaning(0, 6, 4, .3), rounded(0, 0, 110, 84, 8), 5)
    draw_on(s, tab, loop(rounded(6, 6, 98, 72, 3)), DETAIL)
    draw_on(s, tab, [(6, 64), (104, 64)], DETAIL)
    draw_on(s, tab, [(20, 71), (12, 71)], BOLD)
    draw_on(s, tab, [(16, 75), (12, 71), (16, 67)], BOLD)
    draw_on(s, tab, [(40, 71), (70, 71)], EDGE)
    for k in range(3):
        v = 48 - 17*k
        draw_on(s, tab, loop(rounded(12, v - 6, 14, 12, 2)), EDGE)
        draw_on(s, tab, [(32, v + 2), (78 - 8*k, v + 2)], EDGE if k == 0 else DETAIL)
        draw_on(s, tab, [(32, v - 3), (62, v - 3)], DETAIL)
        draw_on(s, tab, [(94, v + 3), (97, v), (94, v - 3)], DETAIL)
    draw_on(s, tab, circle(55, 2.6, 1, n=10), DETAIL)
