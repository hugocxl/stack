from scenes.redraws._s0 import BOLD, DETAIL, EDGE, GUIDE, draw_on, slab, tube, xz

DESCRIPTION = "A single carrying clamp bar lifts a row of five separate blocks together off the bench by their tabs."


def draw(s):
    s.box(-10, -10, 0, 150, 50, 5, 3)
    for k in range(5):
        x = 6 + k*26
        s.line([(x + 8, 10, 5), (x + 8, 10, 22)], GUIDE, dashed=True)
    s.box(0, 0, 66, 128, 16, 8, 3, BOLD)
    tube(s, [(64, 8, 74), (64, 8, 96)], 2.4)
    s.box(52, 2, 96, 24, 12, 6, 3)
    for k in range(5):
        x = 6 + k*26
        s.box(x + 4, 4, 52, 8, 8, 14, 1.5)
        s.box(x, 0, 28, 18, 20, 24 - (k % 2)*4, 2)
        draw_on(s, xz(x, 20, 28), [(4, 6), (14, 6)], DETAIL)
