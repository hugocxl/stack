from scenes.redraws._s1 import BOLD, DETAIL, EDGE, open_book, pencil, seg

DESCRIPTION = "An open attendance register has a grid of rows with checks down the day's column and a pencil beside it."


def draw(s):
    left, right = open_book(s, 0, 0, 0, 120, 78)
    for k in range(10):
        v = 8 + k*6.5
        seg(s, left, [(6, v), (54, v)], DETAIL)
        seg(s, left, [(8, v + 3.2), (8 + (26, 20, 30, 24, 18, 28, 22, 26, 20)[k % 9], v + 3.2)], DETAIL)
        seg(s, right, [(4, v), (54, v)], DETAIL)
    for u in range(10, 56, 8):
        seg(s, right, [(u, 8), (u, 73)], DETAIL)
    for k in range(9):
        u0 = 10 + (k % 3)*8
        seg(s, right, [(u0 + 1.5, 11.5 + k*6.5), (u0 + 3, 13 + k*6.5), (u0 + 6, 9.5 + k*6.5)], EDGE)
    for k in range(9):
        if k != 5:
            seg(s, right, [(35.5, 11.5 + k*6.5), (37, 13 + k*6.5), (40, 9.5 + k*6.5)], BOLD)
    pencil(s, (112, 66, 6), (128, 100, 1))
