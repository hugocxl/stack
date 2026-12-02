from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, oval, rrect, seg, turned

DESCRIPTION = "A folded newspaper lies on the desk with a loupe standing over its bold headline."


def draw(s):
    W, D = 100, 120
    s.box(0, 0, 0, W, D, 3, .6)
    s.box(0, 0, 3, W, D, 1.2, .6)
    p = fz(0, 0, 4.2)
    s.line([p(4, 4), p(W - 4, 4)], DETAIL)
    s.line([p(8, 14), p(W - 8, 14)], BOLD)
    s.line([p(8, 19), p(W - 30, 19)], BOLD)
    rrect(s, p, 8, 26, 50, 34, 1, DETAIL)
    s.line([p(12, 56), p(28, 40), p(38, 48), p(54, 30)], DETAIL)
    for col in range(3):
        for k in range(12):
            u = 8 + col*31
            v = 66 + k*4.2
            if col == 2 and k < 0:
                continue
            seg(s, p, (u, v), (u + 26 - (k % 4 == 3)*8, v))
    for k in range(8):
        seg(s, p, (64, 28 + k*4), (92, 28 + k*4))
    turned(s, [(12, 0), (12, 2), (9.5, 14), (10, 17)], 50, 16, 4.2, ink=BOLD)
