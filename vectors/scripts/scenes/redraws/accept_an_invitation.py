from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, ring_plate, rounded, slab, tube, xy, xz

DESCRIPTION = "A sealed envelope slides out of the brass mail slot of a panelled front door, a check badge beside it."


def draw(s):
    door = slab(s, xz(0, 0, 0), rounded(0, 0, 78, 120, 2), 6)
    for u, v, w, h in ((8, 8, 26, 34), (44, 8, 26, 34), (8, 82, 26, 30), (44, 82, 26, 30)):
        draw_on(s, door, loop(rounded(u, v, w, h, 1.5)), DETAIL)
    tube(s, [(70, 0, 58), (70, 7, 58)], 1.4)
    tube(s, [(70, 7, 58), (70, 7, 46)], 1.6)
    ring_plate(s, xz(0, 2, 0), rounded(12, 56, 50, 16, 3), rounded(16, 61, 42, 6, 2), 2)
    s.box(19, -10, 63, 36, 40, 1.6, 1.5)
    top = xy(19, -10, 64.6)
    draw_on(s, top, [(0, 22), (18, 32), (36, 22)], DETAIL)
    draw_on(s, top, loop(rounded(24, 30, 7, 6, 1)), BOLD)
    badge(s, "check", 74, 8, 104, 10)
