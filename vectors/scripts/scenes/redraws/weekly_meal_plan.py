from scenes.redraws._s9 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A thick ring-bound weekly meal planner sets a plate between a fork and a knife in each day column."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 150, 84, 14, 7, 1)
    for c in range(7):
        x, y, w, h = cell(c, 0)
        cx, cy = x + w/2, y + h*.55
        ink = BOLD if c == 3 else EDGE
        page.circle(cx, cy, 6.4, ink)
        page.circle(cx, cy, 4, DETAIL)
        page.line([(cx - 9, cy - 7), (cx - 9, cy + 7)], ink)
        page.line([(cx + 9, cy - 7), (cx + 9, cy + 7)], ink)
        page.rect(x + 3, y + 4, w - 6, 3, 1, GUIDE)
