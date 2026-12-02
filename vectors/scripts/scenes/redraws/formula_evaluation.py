from scenes.redraws._s3 import BOLD, DETAIL, EDGE, fz, keycap, rrect, seg

DESCRIPTION = "A desk calculator lies flat with its display above a grid of keys, the equals key highlighted."


def draw(s):
    w, d = 58, 86
    s.box(0, 0, 0, w, d, 7, 4)
    top = fz(0, 0, 7)
    rrect(s, top, 5, 5, w - 10, 20, 2, EDGE)
    rrect(s, top, 8, 8, w - 16, 14, 1.2, DETAIL)
    for k in range(4):
        seg(s, top, (w - 14 - k*7, 13), (w - 14 - k*7, 18), DETAIL)
        seg(s, top, (w - 14 - k*7, 18), (w - 10.5 - k*7, 18), DETAIL)
    kw, gap = 10.5, 2.5
    for j in range(5):
        for i in range(4):
            x, y = 5 + i*(kw + gap), 30 + j*(kw + gap)
            last = (i, j) == (3, 4)
            keycap(s, x, y, 7, kw, kw, 2.4, BOLD if last else EDGE)
            k = fz(x + kw/2, y + kw/2, 9.4)
            if i == 3 and j == 1:
                seg(s, k, (-2.5, 0), (2.5, 0)); seg(s, k, (0, -2.5), (0, 2.5))
            if i == 3 and j == 2:
                seg(s, k, (-2.5, 0), (2.5, 0))
            if last:
                seg(s, k, (-2.5, -1.2), (2.5, -1.2), BOLD); seg(s, k, (-2.5, 1.2), (2.5, 1.2), BOLD)
