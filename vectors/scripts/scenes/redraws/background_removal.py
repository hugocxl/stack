from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, loop, rounded, slab, smooth, xz

DESCRIPTION = "A pear cutout stands forward from a checkerboard backing, leaving an open pear-shaped hole behind."

PEAR = [(44, 4), (56, 7), (63, 16), (63, 27), (57, 36), (54, 44), (53, 52), (49, 58), (44, 59), (39, 58),
        (35, 52), (34, 44), (31, 36), (25, 27), (25, 16), (32, 7)]


def draw(s):
    board = slab(s, xz(0, 0, 0), rounded(0, 0, 90, 72, 3), 4)
    for k in range(1, 6):
        draw_on(s, board, [(15*k, 2), (15*k, 70)], GUIDE)
    for k in range(1, 5):
        draw_on(s, board, [(2, 14.4*k), (88, 14.4*k)], GUIDE)
    pear = smooth(PEAR, 5, closed=True)
    draw_on(s, board, loop(pear), EDGE)
    front = slab(s, xz(-8, 24, 14), pear, 3, BOLD)
    draw_on(s, front, [(44, 59), (45, 64), (49, 68)], EDGE)
    draw_on(s, front, loop(smooth([(47, 63), (54, 68), (62, 67), (56, 62)], 4, closed=True)), DETAIL)
