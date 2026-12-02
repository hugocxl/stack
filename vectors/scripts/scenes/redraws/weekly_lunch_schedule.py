from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A ring-bound weekly calendar marks its midday row with three latched lunchboxes on alternate days."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 140, 90, 16, 5, 3)
    for c in range(5):
        x, y, w, h = cell(c, 0)
        page.rect(x + 4, y + h - 7, 10, 3, 1, GUIDE)
    for c in (0, 2, 4):
        x, y, w, h = cell(c, 1)
        box = page.at(0, 0, 0).raised([(x + 5, y + 4), (x + w - 5, y + 4), (x + w - 5, y + h - 8), (x + 5, y + h - 8)], 2.4, BOLD if c == 2 else EDGE)
        box.line([(x + 5, y + h - 12), (x + w - 5, y + h - 12)], DETAIL)
        box.line([(x + w/2 - 4, y + h - 8), (x + w/2 - 4, y + h - 5), (x + w/2 + 4, y + h - 5), (x + w/2 + 4, y + h - 8)], EDGE)
