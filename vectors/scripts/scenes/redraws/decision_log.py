from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import _strokes
from scenes.redraws._s2 import line, open_book

DESCRIPTION = "An open ruled logbook lists checked entries with short date fields, the newest entry ticked in bold, and a pen lies beside it."


def check(s, page, u, v, size, ink):
    for stroke in _strokes("check", size):
        line(s, page, [(u + a, v + b) for a, b in stroke], ink)


def draw(s):
    left, right = open_book(s)
    for page, offset in ((left, 0), (right, 6)):
        line(s, page, [(offset + 6, 76), (offset + 50, 76)], EDGE)
        line(s, page, [(offset + 14, 80), (offset + 14, 6)], DETAIL)
        for i, v in enumerate((64, 52, 40, 28, 16)):
            newest = page is right and i == 2
            line(s, page, [(offset + 4, v - 4), (offset + 52, v - 4)], DETAIL)
            if page is left or i <= 2:
                check(s, page, offset + 9, v + 1.5, 3.2, BOLD if newest else EDGE)
                line(s, page, [(offset + 18, v), (offset + 18 + (26, 20, 30, 22, 18)[i], v)], EDGE if newest else DETAIL)
                line(s, page, [(offset + 46, v), (offset + 52, v)], DETAIL)
    s.tube([(140, 8, 3.5), (140, 70, 3.5)], 2.2)
    s.tube([(140, 70, 3.5), (140, 75, 3.5)], .8)
