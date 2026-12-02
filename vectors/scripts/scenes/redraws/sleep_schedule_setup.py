from scenes.redraws._s8 import moon, BOLD, DETAIL, EDGE, GUIDE, arc_pts, calendar

DESCRIPTION = "A ring-bound desk calendar has a crescent in its header and repeats a small bed symbol across its evening row."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 140, 92, 16, 7, 3)
    moon(page, 16, 74, 5, BOLD)
    for c in range(7):
        x, y, w, h = cell(c, 2)
        ink = BOLD if c == 3 else EDGE
        page.line([(x + 3, y + 4), (x + 3, y + h - 5)], ink)
        page.line([(x + 3, y + 7), (x + w - 3, y + 7), (x + w - 3, y + 4)], ink)
        page.rect(x + 5, y + 8, 4, 3, 1, ink)
