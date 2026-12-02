from scenes.redraws._s4 import *

DESCRIPTION = "Five drinking glasses stand in a row on a tray, each filled to a different level, the latest one in front."


def draw(s):
    tray(s, 0, 0, 0, 160, 44, 6, 5)
    levels = (.45, .7, .55, .85, .35)
    for i, lv in enumerate(levels):
        x, y = 18 + i*31, 22
        h = 40
        ink = BOLD if i == 4 else EDGE
        turned(s, [(8.5, 0), (9.5, 2), (11, h)], x, y, 6, ink, steps=2)
        s.ellipse(x, y, 6 + h, 10, 10, DETAIL)
        r = 9.5 + 1.5*lv
        s.line([(x + a, y + b, 6 + h*lv) for a, b in oval(0, 0, r, r, -45, 135, 24)], DETAIL if i < 4 else BOLD)


def date_mark(page, u, v, scale=1):
    """A small calendar-date mark printed on a page (shared with other journal figures)."""
    page.frame(u, v, 10*scale, 8*scale, 1, DETAIL)
    page.rows(u, v + 2.6*scale, (10*scale,))
    for x in (u + 2*scale, u + 8*scale):
        page.line([(x, v - 1.3*scale), (x, v + 1.2*scale)], EDGE)
