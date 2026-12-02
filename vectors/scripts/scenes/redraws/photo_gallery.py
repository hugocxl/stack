from geometry import BOLD, DETAIL
from scenes.redraws._s6 import open_book, picture

DESCRIPTION = "An open photo album shows mounted prints with corner tabs, the largest print on the right page in bold."


def draw(s):
    lf, rf = open_book(s, 0, 0, 0, 70, 90, pages=5)
    for (u, v, w, h) in ((8, 8, 26, 34), (38, 8, 26, 20), (8, 50, 56, 32)):
        picture(lf, u, v, w, h)
    picture(rf, 8, 10, 54, 40, BOLD)
    picture(rf, 8, 58, 24, 24)
    picture(rf, 38, 58, 24, 24)
    for (u, v) in ((8, 10), (62, 10), (8, 50), (62, 50)):
        rf.line([(u - 2, v), (u, v - 2)], DETAIL)
