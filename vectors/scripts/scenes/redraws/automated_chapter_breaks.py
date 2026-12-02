from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, loop, slab, xz

DESCRIPTION = "A chapter flag is planted at the boundary between two clip segments on a video timeline track."


def draw(s):
    s.box(0, 0, 0, 160, 28, 6, 4)
    for x0, w in ((6, 68), (82, 72)):
        s.box(x0, 5, 6, w, 18, 12, 3)
        face = xz(x0, 23, 6)
        for k in range(int(w // 17)):
            u = 4 + k*17
            draw_on(s, face, loop([(u, 3), (u + 13, 3), (u + 13, 9), (u, 9)]), DETAIL)
    s.tube([(78, 14, 6), (78, 14, 72)], 1.6, EDGE)
    slab(s, xz(78, 14, 50), [(0, 0), (34, 0), (27, 10), (34, 20), (0, 20)], 2.5, BOLD)
