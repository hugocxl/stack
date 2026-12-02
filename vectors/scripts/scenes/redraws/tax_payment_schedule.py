from scenes.redraws._s8 import BOLD, DETAIL, EDGE, GUIDE, calendar

DESCRIPTION = "A ring-bound tax calendar shows a treasury emblem in its header and a coin mark on each quarterly due date, the next one bold."


def draw(s):
    page, cell = calendar(s, 0, 0, 0, 130, 96, 16, 4, 3)
    page.loop([(108, 74), (122, 74), (115, 80)], EDGE)
    for x in (110, 115, 120):
        page.line([(x, 69), (x, 73)], EDGE)
    for c, r in ((0, 0), (1, 1), (2, 2), (3, 1)):
        x, y, w, h = cell(c, r)
        ink = BOLD if c == 1 else EDGE
        page.circle(x + w/2, y + h/2, 7, ink)
        page.line([(x + w/2, y + h/2 - 4), (x + w/2, y + h/2 + 4)], ink)
