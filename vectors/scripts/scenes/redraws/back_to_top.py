from scenes.redraws._kit import arrow
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, ring_plate, rounded, slab, xz

DESCRIPTION = "On an upright slider rail, the grip is pushed all the way up to the top stop, a thick arrow beside it pointing up."


def draw(s):
    s.box(-10, -14, 0, 60, 34, 5, 3)
    rail = ring_plate(s, xz(0, 0, 5), rounded(0, 0, 40, 120, 6), rounded(16, 12, 8, 96, 4), 6)
    for k in range(10):
        draw_on(s, rail, [(4, 14 + k*10), (10, 14 + k*10)], DETAIL)
    s.box(-2, -6, 117, 44, 12, 6, 2)
    s.box(8, -2, 96, 24, 10, 16, 3, BOLD)
    draw_on(s, xz(8, 8, 96), [(6, 8), (18, 8)], DETAIL)
    arrow(s, [(56, 0, 30), (56, 0, 108)], BOLD, 9)
