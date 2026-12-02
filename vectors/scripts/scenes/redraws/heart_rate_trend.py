from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, rrect, seg

DESCRIPTION = "A fitness watch lies flat with its strap open, a heart-rate trace sweeping across its screen."


def draw(s):
    # Strap halves along y.
    s.box(14, -50, 0, 28, 46, 3, 3)
    for k in range(6):
        s.line([(28 - 1.6, -42 + k*6, 3), (28 + 1.6, -42 + k*6, 3)], DETAIL)
    s.box(14, 42, 0, 28, 50, 3, 3)
    s.box(16, 82, 3, 24, 6, 3, 1)
    # Case and screen.
    s.box(4, -8, 0, 48, 54, 12, 9)
    s.box(52, 12, 4, 4, 8, 6, 2)
    top = fz(4, -8, 12)
    rrect(s, top, 5, 5, 38, 44, 7, EDGE)
    s.line([top(10, 30), top(16, 30), top(19, 22), top(23, 38), top(27, 26), top(30, 30), top(38, 30)], BOLD)
    seg(s, top, (12, 14), (28, 14))
    seg(s, top, (12, 40), (22, 40))
