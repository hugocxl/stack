from scenes.redraws._s0 import BOLD, DETAIL, EDGE, draw_on, lens, tube, xy, xz

DESCRIPTION = "A rack of five stacked step trays traces an agent's run, a magnifier singling out the third step."


def draw(s):
    W, D = 70, 50
    for x, y in ((2, 2), (W - 2, 2), (2, D - 2)):
        tube(s, [(x, y, 0), (x, y, 112)], 1.6)
    for k in range(5):
        z = 6 + k*22
        focal = k == 2
        s.box(0, 0, z, W, D, 5, 3, BOLD if focal else EDGE)
        top = xy(0, 0, z + 5)
        s.box(8, 10, z + 5, 14, 14, 5, 2)
        draw_on(s, top, [(28, 22), (28 + (30 if k % 2 else 22), 22)], DETAIL)
        draw_on(s, top, [(28, 14), (28 + (18 if k % 2 else 26), 14)], DETAIL)
        front = xz(0, D, z)
        draw_on(s, front, [(W - 12, 2.5), (W - 6, 2.5)], DETAIL)
    tube(s, [(W - 2, D - 2, 0), (W - 2, D - 2, 112)], 1.6)
    lens(s, 50, D + 22, 56, 20, (1, -1.1))
