from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, slab, tube, xz

DESCRIPTION = "A stretched canvas slides up out of an artist's zipped portfolio case, an upward arrow badge beside it."


def draw(s):
    back = slab(s, xz(0, 0, 0), rounded(0, 0, 110, 80, 4), 3)
    canvas = slab(s, xz(14, 4, 52), rounded(0, 0, 70, 54, 1), 4, BOLD)
    draw_on(s, canvas, [(6, 6), (26, 30), (38, 20), (52, 36), (64, 6)], EDGE)
    draw_on(s, canvas, loop(rounded(46, 38, 9, 9, 4.4)), DETAIL)
    front = slab(s, xz(0, 10, 0), rounded(0, 0, 110, 62, 4), 3)
    draw_on(s, front, [(4, 58), (106, 58)], DETAIL)
    for k in range(26):
        draw_on(s, front, [(6 + 3.8*k, 57), (6 + 3.8*k, 59)], DETAIL)
    for u in (36, 70):
        tube(s, [(u, 11, 62), (u, 11, 70), (u + 4, 11, 74)][:2], 1.2)
    tube(s, [(36, 11, 70), (40, 11, 76), (66, 11, 76), (70, 11, 70)], 1.6)
    draw_on(s, front, loop(rounded(40, 22, 30, 16, 2)), DETAIL)
    draw_on(s, front, [(45, 30), (60, 30)], DETAIL)
    badge(s, "up", 104, 18, 92, 9)
