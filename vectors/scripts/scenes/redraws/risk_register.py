from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import warning
from scenes.redraws._s2 import circle, line, open_book

DESCRIPTION = "An open ledger lays out a three-row risk register with severity dots in ruled columns, a warning triangle standing at its upper corner."


def draw(s):
    left, right = open_book(s)
    for page, offset in ((left, 0), (right, 6)):
        line(s, page, [(offset + 4, 72), (offset + 54, 72)], EDGE)
        for u in (16, 40):
            line(s, page, [(offset + u, 78), (offset + u, 14)], DETAIL)
        for i, v in enumerate((62, 46, 30)):
            line(s, page, [(offset + 4, v - 8), (offset + 54, v - 8)], DETAIL)
            if page is left:
                circle(s, page, offset + 9, v - 1, 2.4, BOLD if i == 0 else DETAIL)
                line(s, page, [(offset + 19, v), (offset + 19 + (18, 14, 16)[i], v)], EDGE)
                line(s, page, [(offset + 19, v - 4), (offset + 30, v - 4)], DETAIL)
            else:
                for k in range(3 - i):
                    circle(s, page, offset + 8 + k*3, v - 1, 1.1, BOLD if i == 0 else EDGE)
                line(s, page, [(offset + 19, v), (offset + 36, v)], DETAIL)
                line(s, page, [(offset + 44, v), (offset + 52, v)], DETAIL)
    warning(s, 112, -4, 3, 34)
