from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, slab, smooth, xy, xz

DESCRIPTION = "A rough blank enters one side of a two-part die press while a finished casting emerges from the other side."


def draw(s):
    s.box(0, 0, 0, 150, 50, 8, 3)
    s.box(4, 10, 8, 40, 30, 8, 3)
    s.box(10, 14, 16, 26, 20, 10, 1)
    draw_on(s, xy(10, 14, 26), [(3, 4), (9, 8), (6, 14), (14, 16), (20, 10)], DETAIL)
    s.box(50, 0, 8, 50, 50, 16, 3)
    for x in (54, 94):
        s.box(x, 4, 24, 4, 4, 50, 1)
    s.box(50, 0, 50, 50, 50, 16, 3)
    s.box(46, -4, 74, 58, 58, 6, 3)
    draw_on(s, xz(50, 50, 24), [(4, 2), (46, 2)], DETAIL)
    draw_on(s, xz(50, 50, 24), [(4, 24), (46, 24)], DETAIL)
    s.box(104, 10, 8, 40, 30, 8, 3)
    body = smooth([(4, 4), (22, 2), (24, 14), (12, 18), (2, 12)], 4, closed=True)
    slab(s, xy(110, 14, 30), body, 14, BOLD)
    draw_on(s, xy(110, 14, 30), smooth([(8, 8), (16, 7), (17, 12), (10, 13)], 3, closed=True), DETAIL)
