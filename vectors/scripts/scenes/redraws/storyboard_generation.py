from scenes.redraws._kit import badge
from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A spiral-bound storyboard pad stands on its easel back with three sequential sketch panels, and a plus badge marks the next blank one."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 150, 84, 16, 4, 1)
    sketches = [
        [(0, 0), (8, 10), (14, 4), (24, 16)],
        [(0, 4), (10, 14), (20, 14), (24, 4)],
        [(0, 12), (12, 2), (24, 12)],
    ]
    for c in range(4):
        x, y, w, h = cell(c, 0)
        page.rect(x + 3, y + 22, w - 6, h - 26, 1.5, EDGE if c < 3 else GUIDE)
        page.rules(x + 4, y + 14, [w - 12, w - 20], 5, GUIDE)
        if c < 3:
            page.line([(x + 6 + a, y + 30 + b) for a, b in sketches[c]], DETAIL)
            page.circle(x + w - 10, y + h - 12, 3, DETAIL)
    badge(s, "plus", 150, 4, 50, 12)
