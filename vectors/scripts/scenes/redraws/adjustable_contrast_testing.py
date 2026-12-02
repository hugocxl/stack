from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, ring_plate, rounded, tube, xy, xz

DESCRIPTION = "A dark hatched plate and a light plate slide apart along a grooved track beneath a lit sample frame."


def draw(s):
    s.box(0, 0, 0, 140, 44, 6, 4)
    top = xy(0, 0, 6)
    draw_on(s, top, [(6, 22), (134, 22)], DETAIL)
    for x in (44, 96):
        tube(s, [(x, 20, 6), (x, 20, 62)], 1.5)
    ring_plate(s, xz(0, 22, 0), rounded(36, 56, 68, 50, 3), rounded(42, 62, 56, 38, 2), 3, BOLD)
    for k in range(5):
        u = 48 + k*11
        s.line([(u, 25, 112), (u - 4, 25, 120)][:1] + [(u, 25, 116)], DETAIL)
    s.box(8, 8, 6, 50, 28, 3, 2)
    dark = xy(8, 8, 9)
    for k in range(1, 12):
        a = k*6.5
        draw_on(s, dark, [(max(0, a - 28) + 1, min(a, 28) - 1), (min(a, 50) - 1, max(0, a - 50) + 1)], DETAIL)
    s.box(84, 8, 6, 50, 28, 3, 2)
    draw_on(s, xy(84, 8, 9), loop(rounded(4, 4, 42, 20, 1.5)), DETAIL)
