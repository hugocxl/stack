from scenes.redraws._s3 import BOLD, DETAIL, EDGE, circle, fz, rrect, seg
from scenes.redraws.hotel_search import magnifier

DESCRIPTION = "An open ring binder holds pages of member card sleeves, a magnifier raised over one card."


def draw(s):
    W, D = 70, 92
    s.box(0, 0, 0, 2*W + 10, D, 3, 2)
    s.box(W, 0, 3, 10, D, 3, 1)
    for x0 in (2, W + 8):
        s.box(x0, 3, 3, W - 2, D - 6, 2.4, 1)
        page = fz(x0, 3, 5.4)
        for i in range(2):
            for j in range(3):
                u, v = 5 + i*31, 5 + j*28
                rrect(s, page, u, v, 27, 24, 1.5, DETAIL)
                circle(s, page, u + 7, v + 12, 3.4, DETAIL)
                seg(s, page, (u + 13, v + 14), (u + 23, v + 14))
                seg(s, page, (u + 13, v + 10), (u + 20, v + 10))
    for k in range(3):
        y = 16 + k*30
        s.line([(W + 2 + a, y, 6 + b) for a, b in [(0, 0), (0, 4), (3, 7), (6, 7), (9, 4), (9, 0)]], EDGE)
    rrect(s, fz(W + 8, 3, 5.6), 36, 33, 27, 24, 1.5, BOLD)
    magnifier(s, W + 58, 56, 34, 14)
