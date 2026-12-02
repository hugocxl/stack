from scenes.redraws._s0 import BOLD, DETAIL, EDGE, arc, circle, draw_on, slab, tube, xz

DESCRIPTION = "An archery target on a tripod easel has its bullseye centred on a printed head-and-shoulders pictogram."


def draw(s):
    tube(s, [(50, -26, 0), (50, -4, 70)], 1.8)
    for x in (14, 86):
        tube(s, [(x, 8, 0), (50 + (x - 50)*.3, 4, 92)], 1.8)
    face = slab(s, xz(0, 4, 20), circle(50, 50, 48, n=96)[:-1], 8)
    for r in (40, 31, 22):
        draw_on(s, face, circle(50, 50, r, n=80), DETAIL)
    draw_on(s, face, circle(50, 50, 13, n=60), BOLD)
    draw_on(s, face, circle(50, 54, 4, n=30), BOLD)
    draw_on(s, face, arc(50, 41, 7, 160, 20, 16), BOLD)
