from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A ring-bound shift calendar shows raised availability blocks across its week, and a circular sync badge overlaps its corner."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 140, 92, 16, 7, 3)
    for c, r, n in ((0, 0, 1), (1, 1, 2), (2, 0, 1), (3, 2, 1), (4, 1, 1), (5, 0, 2), (6, 2, 1)):
        x, y, w, h = cell(c, r)
        hh = h*n - 3
        y0 = y - h*(n - 1)
        page.at(0, 0, 0).raised([(x + 2, y0 + 1.5), (x + w - 2, y0 + 1.5), (x + w - 2, y0 + 1.5 + hh), (x + 2, y0 + 1.5 + hh)], 1.6, BOLD if c == 3 else EDGE)
    badge(s, "refresh", 140, 6, 86, 13)
