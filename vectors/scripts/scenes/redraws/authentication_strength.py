from math import cos, radians, sin

from scenes.redraws._s0 import BOLD, DETAIL, EDGE, circle, draw_on, loop, rods, rounded, slab, xz, yz

DESCRIPTION = "A heavy combination padlock carries three number wheels and a strength gauge whose bars are all lit."


def draw(s):
    shackle = [(16, -8, 52)] + [(46 + 30*cos(radians(a)), -8, 52 + 30*sin(radians(a))) for a in range(180, -1, -10)] + [(76, -8, 52)]
    rods(s, [[(x, y, z) for x, y, z in shackle]], 4.6)
    s.box(0, -24, 0, 92, 30, 56, 8)
    face = xz(0, 6, 0)
    for k in range(3):
        u = 22 + 16*k
        draw_on(s, face, loop(rounded(u - 6, 26, 12, 20, 2.5)), EDGE)
        for d in (-6, 0, 6):
            draw_on(s, face, [(u - 3, 36 + d), (u + 3, 36 + d)], DETAIL if d else EDGE)
    for k in range(4):
        draw_on(s, face, loop(rounded(18 + 15*k, 10, 11, 6, 1.5)), BOLD)
