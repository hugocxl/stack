from scenes.redraws._kit import badge
from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, leaning, loop, rounded, slab, xy, xz

DESCRIPTION = "A small receipt printer feeds out a security code slip printed with three rows of grouped code blocks, a lock badge on the slip."


def draw(s):
    s.box(0, 0, 0, 70, 60, 34, 6)
    top = xy(0, 0, 34)
    draw_on(s, top, loop(rounded(10, 20, 50, 3, 1.5)), EDGE)
    front = xz(0, 60, 0)
    draw_on(s, front, [(8, 8), (22, 8)], DETAIL)
    draw_on(s, front, loop(rounded(56, 6, 6, 4, 1.5)), BOLD)
    slip = slab(s, leaning(14, 22, 34, -.25), [(0, 0), (42, 0), (42, 70), *[(42 - 3.5*k, 70 + (2 if k % 2 else 0)) for k in range(1, 12)], (0, 70)], .6)
    for row in range(3):
        for g in range(3):
            draw_on(s, slip, loop(rounded(4 + g*12.5, 46 - row*12, 10, 6, 1)), EDGE if row else BOLD)
    draw_on(s, slip, [(4, 10), (30, 10)], DETAIL)
    badge(s, "lock", 58, 26, 92, 9)
