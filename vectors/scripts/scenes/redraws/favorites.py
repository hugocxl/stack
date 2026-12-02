from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, seg

DESCRIPTION = "An open folio lies flat with one page lifted at its corner and a folded bookmark clipped over that corner."


def draw(s):
    W, D = 64, 86
    for x0, sign in ((0, 1), (W + 4, 1)):
        s.box(x0, 0, 0, W, D, 6, 1.5)
    s.box(W - 1, 0, 0, 6, D, 4, 2)
    for x0 in (0, W + 4):
        page = fz(x0, 0, 6)
        for v in range(12, D - 8, 7):
            seg(s, page, (8, v), (W - 10, v))
    # The right-hand page lifts from the spine about the y axis.
    lift = lambda u, v: (W + 4 + u*.94, v, 6 + u*.34)
    s.face([lift(u, v) for u, v in [(0, 2), (W - 2, 2), (W - 2, D - 2), (0, D - 2)]], EDGE)
    for v in range(12, D - 8, 7):
        s.line([lift(8, v), lift(W - 12, v)], DETAIL)
    # A triangular bookmark folded over the lifted page's near corner.
    c = lift(W - 2, D - 2)
    s.face([lift(W - 22, D - 2), lift(W - 2, D - 2), lift(W - 2, D - 22)], BOLD)
    s.face([(c[0], c[1] - 20, c[2]), (c[0], c[1], c[2]), (c[0], c[1], c[2] - 6), (c[0], c[1] - 20, c[2] - 6)], BOLD)
