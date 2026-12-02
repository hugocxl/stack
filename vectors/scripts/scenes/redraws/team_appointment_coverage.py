from geometry import rounded
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, calendar, profile

DESCRIPTION = "A standing appointment calendar holds small raised nameplates on three dates, showing who covers each day."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 140, 92, 16, 5, 3)
    for c, r in ((0, 1), (2, 0), (3, 2)):
        x, y, w, h = cell(c, r)
        n = page.key(x + 2, y + 4, w - 4, h - 8, 2, 2, BOLD if c == 2 else EDGE)
        profile(n, x + 8, y + h/2, 4, BOLD if c == 2 else EDGE)
        n.line([(x + 14, y + h/2), (x + w - 5, y + h/2)], DETAIL)
