from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, keycaps, loop, rounded, slab, xy, xz

DESCRIPTION = "A chipped credit card stands in a card terminal's slot, a balance bar along its lower edge filled part of the way."


def draw(s):
    s.box(0, 0, 0, 70, 100, 14, 8)
    top = xy(0, 0, 14)
    draw_on(s, top, loop(rounded(10, 6, 50, 4, 2)), EDGE)
    face = slab(s, xz(5, 8, 14), rounded(0, 0, 60, 40, 4), 1.4)
    draw_on(s, face, loop(rounded(6, 22, 10, 8, 2)), EDGE)
    draw_on(s, face, [(6, 26), (16, 26)], DETAIL)
    draw_on(s, face, [(11, 22), (11, 30)], DETAIL)
    for k in range(4):
        draw_on(s, face, [(6 + 12*k, 15), (14 + 12*k, 15)], DETAIL)
    draw_on(s, face, loop(rounded(6, 5, 48, 5, 2.4)), EDGE)
    draw_on(s, face, loop(rounded(6.8, 5.8, 30, 3.4, 1.7)), BOLD)
    draw_on(s, top, loop(rounded(10, 20, 50, 24, 3)), EDGE)
    draw_on(s, top, [(16, 30), (44, 30)], DETAIL)
    draw_on(s, top, [(16, 36), (34, 36)], DETAIL)
    keycaps(s, 12, 52, 14, 3, 4, 10, 3.2, 2.4)
