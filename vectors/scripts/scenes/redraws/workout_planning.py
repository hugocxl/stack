from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A ring-bound desk calendar raises a small dumbbell token on the planned workout date in its month grid."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 128, 96, 16, 5, 4)
    for c in range(5):
        for r in range(4):
            x, y, w, h = cell(c, r)
            page.line([(x + 3, y + h - 4), (x + 8, y + h - 4)], GUIDE)
    x, y, w, h = cell(3, 2)
    tile = page.at(0, 0, 0).raised([(x + 1.5, y + 1.5), (x + w - 1.5, y + 1.5), (x + w - 1.5, y + h - 1.5), (x + 1.5, y + h - 1.5)], 2, BOLD)
    cx, cy = x + w/2, y + h/2 - 1
    tile.line([(cx - 7, cy), (cx + 7, cy)], BOLD)
    for d in (-7, 7):
        tile.rect(cx + d - 2, cy - 4, 4, 8, 1, BOLD)
