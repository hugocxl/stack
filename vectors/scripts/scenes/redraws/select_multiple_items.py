from geometry import BOLD, DETAIL, EDGE
from scenes.redraws._kit import _strokes
from scenes.redraws._s2 import desk_pad, line, rows, rrect

DESCRIPTION = "A spiral desk pad lists three item rows, the first two with checked boxes in bold and the third left open."


def draw(s):
    page = desk_pad(s)
    line(s, page, [(10, 80), (44, 80)], EDGE)
    for i, v in enumerate((62, 42, 22)):
        checked = i < 2
        rrect(s, page, 10, v - 5, 10, 10, 2, BOLD if checked else EDGE)
        if checked:
            line(s, page, [(12, v), (14.5, v - 2.5), (18.5, v + 3)], BOLD)
        rows(s, page, 26, v + 2, (44, 30), 5, EDGE if checked else DETAIL)
