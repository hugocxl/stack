from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fy, rrect, seg

DESCRIPTION = "A library card-catalog drawer is pulled out, its index cards in a row with one card raised."


def draw(s):
    W = 40
    # Cabinet of drawers behind.
    s.box(0, 0, 0, 3*W + 8, 40, 56, 1.5)
    f = fy(0, 40, 0)
    for i in range(3):
        for j in range(2):
            if (i, j) == (1, 1):
                continue
            rrect(s, f, 4 + i*(W + 0), 4 + j*26, W - 4, 22, 1, DETAIL)
            rrect(s, f, 4 + i*W + W/2 - 8, 14 + j*26, 12, 5, .8, DETAIL)
            s.line([f(4 + i*W + W/2 - 2, 10 + j*26), f(4 + i*W + W/2 - 2, 10 + j*26)], DETAIL)
    # The open drawer with cards.
    x0, z0 = 4 + W, 30
    s.box(x0 + 2, 36, z0 + 2, W - 8, 44, 16, 1)
    for k, y in enumerate(range(42, 78, 4)):
        raised = k == 4
        ink = BOLD if raised else EDGE
        top = z0 + (34 if raised else 22)
        s.face([(x0 + 4, y, z0 + 12), (x0 + W - 8, y, z0 + 12), (x0 + W - 8, y, top), (x0 + 4, y, top)], ink)
        if raised:
            seg(s, lambda u, v: (u, y + .01, v), (x0 + 8, top - 4), (x0 + 24, top - 4), BOLD)
            seg(s, lambda u, v: (u, y + .01, v), (x0 + 8, top - 8), (x0 + 20, top - 8))
    s.box(x0, 80, z0, W - 4, 3, 22, 1)
    ff = fy(x0, 83, z0)
    rrect(s, ff, W/2 - 8, 12, 12, 5, .8, EDGE)
