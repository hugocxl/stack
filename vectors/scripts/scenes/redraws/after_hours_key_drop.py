from scenes.redraws._s0 import BOLD, DETAIL, EDGE, arc, circle, draw_on, hanging_key, leaning, loop, rounded, slab, xz

DESCRIPTION = "A toothed room key with its tag slides halfway into the slot of a wall-mounted drop box marked with a crescent moon."


def draw(s):
    slab(s, xz(-8, -4, -10), rounded(0, 0, 92, 110, 2), 3)
    s.box(0, 0, 0, 76, 40, 70, 4)
    top = slab(s, leaning(0, 40, 70, 1.1), rounded(0, 0, 76, 26, 2), 3)
    draw_on(s, top, loop(rounded(16, 12, 44, 5, 2.5)), EDGE)
    front = xz(0, 40, 0)
    draw_on(s, front, loop(rounded(8, 8, 60, 50, 3)), DETAIL)
    draw_on(s, front, circle(60, 16, 2.4, n=16), EDGE)
    draw_on(s, front, arc(36, 36, 11, 60, 300, 24) + arc(42, 36, 9, 260, 100, 20)[1:], EDGE)
    hanging_key(s, 38, 56, 104, BOLD, 1.7)
    slab(s, xz(44, 56.5, 80), rounded(0, 0, 14, 22, 3), 1.2, EDGE)
