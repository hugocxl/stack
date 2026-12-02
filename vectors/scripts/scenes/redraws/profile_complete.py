from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._s6 import circle, open_book, portrait

DESCRIPTION = "An open passport shows its filled photo page and a bold check stamped on the facing visa page."


def draw(s):
    lf, rf = open_book(s, 0, 0, 0, 56, 80, pages=3)
    lf.box(8, 10, 22, 28, 2, EDGE)
    portrait(lf, 19, 24, 20, EDGE)
    lf.rows(34, 34, (16, 12, 14, 10), 6)
    for j in range(3):
        lf.line([(8, 52 + j*6), (48, 52 + j*6)], DETAIL)
    lf.line([(8, 72), (48, 72)], DETAIL, dashed=True)
    rf.loop([(28 + a, 38 + b) for a, b in circle(14)], BOLD)
    rf.loop([(28 + a, 38 + b) for a, b in circle(11)], BOLD)
    rf.glyph("check", 28, 38, 7, BOLD)
    rf.rows(8, 12, (30, 20), 5)
