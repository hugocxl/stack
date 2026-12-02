from scenes.redraws._s4 import *

DESCRIPTION = "A pin stands on a folded relief map laid beside a standing stack of slim location cards."


def draw(s):
    faces = map_fold(s, 0, 0, 0, 2, 50, 100, 10)
    for at in faces:
        for k in range(3):
            path(s, at, smooth([(4, 20 + k*28), (18, 28 + k*28), (34, 22 + k*28), (48, 30 + k*28)], 3), GUIDE)
    path(s, faces[0], [(8, 10), (30, 40), (50, 52)], DETAIL)
    path(s, faces[1], [(0, 52), (30, 70)], DETAIL)
    x, y, z = faces[1](30, 70)
    pin(s, x, y, z, 11, BOLD)
    s.box(126, 0, 0, 50, 100, 6, 3)
    for i in range(6):
        c = F(130, 8 + i*15, 6)
        slab(s, c, squircle(42, 30, 2), 1.2)
        circle(s, c, 7, 22, 2.5, DETAIL)
        lines(s, c, 13, 23, [22], 0)
