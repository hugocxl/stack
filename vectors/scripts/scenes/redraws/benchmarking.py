from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, slab, rounded, turned, tube, xz

DESCRIPTION = "A height gauge on a surface plate compares three sample blocks against its fixed reference standard."


def draw(s):
    s.box(0, 0, 0, 150, 70, 8, 3)
    s.box(10, 10, 8, 26, 26, 6, 2)
    s.box(19, 18, 14, 8, 8, 86, 1.5)
    face = xz(19, 26, 14)
    for k in range(17):
        draw_on(s, face, [(0, 4 + 5*k), (3 if k % 2 else 5, 4 + 5*k)], DETAIL)
    s.box(17, 18, 60, 12, 30, 6, 2)
    s.box(20, 48, 59, 50, 3, 2, .6, BOLD)
    for k, h in enumerate((44, 52, 38)):
        s.box(46 + 30*k, 36, 8, 20, 20, h, 2, BOLD if k == 1 else EDGE)
    s.box(130, 6, 8, 14, 14, 52, 2)
    draw_on(s, xz(130, 20, 8), [(2, 48), (12, 48)], BOLD)
