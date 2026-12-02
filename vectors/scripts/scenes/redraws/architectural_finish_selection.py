from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, circle, draw_on, loop, rounded, slab, xz

DESCRIPTION = "A finish sample board holds six material chips, and the raised wood chip carries a check badge."


def pattern(s, face, kind, w, h):
    if kind == "wood":
        for k in range(5):
            v = 5 + k*5.2
            draw_on(s, face, [(3, v), (w*.4, v + 1.6), (w*.7, v - .8), (w - 3, v + .6)], DETAIL)
    elif kind == "tile":
        for u in (w/3, 2*w/3):
            draw_on(s, face, [(u, 2), (u, h - 2)], DETAIL)
        draw_on(s, face, [(2, h/2), (w - 2, h/2)], DETAIL)
    elif kind == "stone":
        for u, v in ((6, 7), (14, 20), (22, 9), (9, 23), (24, 24), (17, 14)):
            draw_on(s, face, circle(u*w/30, v*h/30, .9, n=10), DETAIL)
    elif kind == "stripe":
        for k in range(1, 6):
            draw_on(s, face, [(k*w/6, 2), (k*w/6, h - 2)], DETAIL)
    elif kind == "weave":
        for k in range(1, 5):
            draw_on(s, face, [(2, k*h/5), (w - 2, k*h/5)], GUIDE)
            draw_on(s, face, [(k*w/5, 2), (k*w/5, h - 2)], GUIDE)


def draw(s):
    s.box(-4, -14, 0, 108, 18, 4, 3)
    board = slab(s, xz(0, 0, 4), rounded(0, 0, 100, 76, 4), 5)
    draw_on(s, board, [(6, 70), (40, 70)], DETAIL)
    chips = [("tile", 0, 1), ("stone", 1, 1), ("stripe", 2, 1), ("plain", 1, 0), ("weave", 2, 0)]
    for kind, col, row in chips:
        u, v = 8 + col*31, 6 + row*31
        face = slab(s, xz(u, 0, 4 + v), rounded(0, 0, 26, 26, 2), -1.6)
        face = xz(u, 1.6, 4 + v)
        pattern(s, face, kind, 26, 26)
    wood = slab(s, xz(8, 9, 10), rounded(0, 0, 26, 26, 2), 9, BOLD)
    pattern(s, wood, "wood", 26, 26)
    badge(s, "check", 37, 13, 39, 6)
