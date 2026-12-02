from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, rounded, slab, xz, xy

DESCRIPTION = "An accordion cash organizer opens its separate compartments, notes standing in each, behind one pooled front pocket."


def draw(s):
    s.box(0, 0, 0, 110, 70, 4, 4)
    for k in range(5):
        y = 6 + k*11
        face = slab(s, xz(2, y, 4), [(0, 0), (106, 0), (106, 44 + k*2), (0, 44 + k*2)], .8)
        draw_on(s, face, loop(rounded(8 + 18*k, 44 + k*2, 16, 5, 1.5)), DETAIL)
        if k < 4:
            slab(s, xz(14 + k*12, y + 5, 4), rounded(0, 0, 56, 54 + 2*k, 1), .5, BOLD if k == 2 else EDGE)
    front = slab(s, xz(0, 70, 0), rounded(0, 0, 110, 20, 4), 3)
    draw_on(s, front, loop(rounded(40, 10, 30, 5, 2.5)), EDGE)
    draw_on(s, front, [(8, 14), (30, 14)], DETAIL)
    s.box(0, 0, 4, 3, 70, 20, 1)
    s.box(107, 0, 4, 3, 70, 20, 1)
